import json
import unittest

from jsonschema.exceptions import ValidationError

from moeralib.node import schemas
from moeralib.node.caller import decode_bodies
from moeralib.node.types import Body, PostingInfo
from moeralib.pruning_validator import validate


def posting(posting_id):
    return {
        "id": posting_id,
        "revisionId": "revision",
        "totalRevisions": 1,
        "ownerName": "alice",
        "bodySrcHash": "",
        "body": json.dumps({"text": posting_id}),
        "heading": posting_id,
        "createdAt": 0,
        "revisionCreatedAt": 0
    }


class LinkedPostingsTest(unittest.TestCase):
    def test_validates_and_decodes_linked_postings_in_feed(self):
        parent = posting("parent")
        child = posting("child")
        parent["linkedPostings"] = [child]
        child["linkedPostings"] = [posting("grandchild")]
        feed = {
            "before": 0, "after": 0, "totalInPast": 0, "totalInFuture": 0,
            "stories": [{
                "id": "story", "feedName": "timeline", "storyType": "posting-added",
                "createdAt": 0, "publishedAt": 0, "moment": 0, "posting": parent
            }]
        }

        validate(feed, schemas.FEED_SLICE_INFO_SCHEMA)
        self.assertIn("linkedPostings", parent)
        result = PostingInfo.from_json(decode_bodies("get_feed_slice", feed)["stories"][0]["posting"])
        self.assertIsInstance(result.linked_postings[0], PostingInfo)
        self.assertIsInstance(result.linked_postings[0].body, Body)
        self.assertEqual("child", result.linked_postings[0].body.text)
        self.assertEqual("grandchild", result.linked_postings[0].linked_postings[0].body.text)
        self.assertIsInstance(child["body"], str)

    def test_rejects_invalid_linked_posting(self):
        parent = posting("parent")
        child = posting("child")
        del child["id"]
        parent["linkedPostings"] = [child]

        with self.assertRaises(ValidationError):
            validate(parent, schemas.POSTING_INFO_SCHEMA)

    def test_rejects_null_linked_posting_inside_nullable_story_posting(self):
        parent = posting("parent")
        parent["linkedPostings"] = [None]
        story = {
            "id": "story", "feedName": "timeline", "storyType": "posting-added",
            "createdAt": 0, "publishedAt": 0, "moment": 0, "posting": parent
        }

        with self.assertRaises(ValidationError):
            validate(story, schemas.STORY_INFO_SCHEMA)

    def test_accepts_missing_null_and_empty_linked_postings(self):
        validate(posting("parent"), schemas.POSTING_INFO_SCHEMA)
        for linked in (None, []):
            parent = posting("parent")
            parent["linkedPostings"] = linked
            validate(parent, schemas.POSTING_INFO_SCHEMA)
            self.assertIn("linkedPostings", parent)
            self.assertEqual(linked, parent["linkedPostings"])


if __name__ == "__main__":
    unittest.main()

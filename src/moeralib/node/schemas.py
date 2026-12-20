# This file is generated

from typing import Any

from ..structure import to_nullable_object_schema, array_schema

COMMENT_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "edit": {
            "type": ["string", "null"]
        },
        "delete": {
            "type": ["string", "null"]
        },
        "viewExternalSource": {
            "type": ["string", "null"]
        },
        "viewReactions": {
            "type": ["string", "null"]
        },
        "viewNegativeReactions": {
            "type": ["string", "null"]
        },
        "viewReactionTotals": {
            "type": ["string", "null"]
        },
        "viewNegativeReactionTotals": {
            "type": ["string", "null"]
        },
        "viewReactionRatios": {
            "type": ["string", "null"]
        },
        "viewNegativeReactionRatios": {
            "type": ["string", "null"]
        },
        "addReaction": {
            "type": ["string", "null"]
        },
        "addNegativeReaction": {
            "type": ["string", "null"]
        },
        "overrideReaction": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

CONTACT_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "viewFeedSubscriber": {
            "type": ["string", "null"]
        },
        "viewFeedSubscription": {
            "type": ["string", "null"]
        },
        "viewFriend": {
            "type": ["string", "null"]
        },
        "viewFriendOf": {
            "type": ["string", "null"]
        },
        "viewBlock": {
            "type": ["string", "null"]
        },
        "viewBlockBy": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

FEED_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "add": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

FRIEND_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

FRIEND_GROUP_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

NODE_NAME_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "manage": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

PEOPLE_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "viewSubscribers": {
            "type": ["string", "null"]
        },
        "viewSubscriptions": {
            "type": ["string", "null"]
        },
        "viewFriends": {
            "type": ["string", "null"]
        },
        "viewFriendOfs": {
            "type": ["string", "null"]
        },
        "viewBlocked": {
            "type": ["string", "null"]
        },
        "viewBlockedBy": {
            "type": ["string", "null"]
        },
        "viewSubscribersTotal": {
            "type": ["string", "null"]
        },
        "viewSubscriptionsTotal": {
            "type": ["string", "null"]
        },
        "viewFriendsTotal": {
            "type": ["string", "null"]
        },
        "viewFriendOfsTotal": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

POSTING_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "edit": {
            "type": ["string", "null"]
        },
        "delete": {
            "type": ["string", "null"]
        },
        "viewExternalSource": {
            "type": ["string", "null"]
        },
        "viewComments": {
            "type": ["string", "null"]
        },
        "viewSharings": {
            "type": ["string", "null"]
        },
        "viewTotalSharings": {
            "type": ["string", "null"]
        },
        "addComment": {
            "type": ["string", "null"]
        },
        "trustComment": {
            "type": ["string", "null"]
        },
        "overrideComment": {
            "type": ["string", "null"]
        },
        "viewReactions": {
            "type": ["string", "null"]
        },
        "viewNegativeReactions": {
            "type": ["string", "null"]
        },
        "viewReactionTotals": {
            "type": ["string", "null"]
        },
        "viewNegativeReactionTotals": {
            "type": ["string", "null"]
        },
        "viewReactionRatios": {
            "type": ["string", "null"]
        },
        "viewNegativeReactionRatios": {
            "type": ["string", "null"]
        },
        "addReaction": {
            "type": ["string", "null"]
        },
        "addNegativeReaction": {
            "type": ["string", "null"]
        },
        "overrideReaction": {
            "type": ["string", "null"]
        },
        "overrideCommentReaction": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

PRIVATE_MEDIA_FILE_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "edit": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

PROFILE_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "edit": {
            "type": ["string", "null"]
        },
        "viewEmail": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

REACTION_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "delete": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

SEARCH_ENTRY_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

STORY_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "edit": {
            "type": ["string", "null"]
        },
        "delete": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

SUBSCRIBER_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "delete": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

SUBSCRIPTION_OPERATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "view": {
            "type": ["string", "null"]
        },
        "delete": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

ASYNC_OPERATION_CREATED_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
    },
    "required": [
        "id",
    ],
    "additionalProperties": False
}

AVATAR_IMAGE_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "mediaId": {
            "type": "string"
        },
        "path": {
            "type": "string"
        },
        "directPath": {
            "type": ["string", "null"]
        },
        "directPathExpiresAt": {
            "type": ["integer", "null"]
        },
        "mimeType": {
            "type": ["string", "null"]
        },
        "width": {
            "type": ["integer", "null"]
        },
        "height": {
            "type": ["integer", "null"]
        },
        "shape": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "mediaId",
        "path",
    ],
    "additionalProperties": False
}

AVATAR_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "mediaId": {
            "type": "string"
        },
        "path": {
            "type": "string"
        },
        "directPath": {
            "type": ["string", "null"]
        },
        "directPathExpiresAt": {
            "type": ["integer", "null"]
        },
        "mimeType": {
            "type": ["string", "null"]
        },
        "width": {
            "type": ["integer", "null"]
        },
        "height": {
            "type": ["integer", "null"]
        },
        "shape": {
            "type": ["string", "null"]
        },
        "ordinal": {
            "type": "integer"
        },
    },
    "required": [
        "id",
        "mediaId",
        "path",
        "ordinal",
    ],
    "additionalProperties": False
}

AVATAR_INFO_ARRAY_SCHEMA = array_schema(AVATAR_INFO_SCHEMA)

AVATAR_ORDINAL_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "ordinal": {
            "type": "integer"
        },
    },
    "required": [
        "id",
        "ordinal",
    ],
    "additionalProperties": False
}

AVATAR_ORDINAL_ARRAY_SCHEMA = array_schema(AVATAR_ORDINAL_SCHEMA)

BLOCKED_INSTANT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "storyType": {
            "type": "string"
        },
        "entryId": {
            "type": ["string", "null"]
        },
        "remoteNodeName": {
            "type": ["string", "null"]
        },
        "remotePostingId": {
            "type": ["string", "null"]
        },
        "remoteOwnerName": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "deadline": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "id",
        "storyType",
        "createdAt",
    ],
    "additionalProperties": False
}

BLOCKED_INSTANT_INFO_ARRAY_SCHEMA = array_schema(BLOCKED_INSTANT_INFO_SCHEMA)

BLOCKED_POSTING_INSTANT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "storyType": {
            "type": "string"
        },
        "remoteOwnerName": {
            "type": ["string", "null"]
        },
        "deadline": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "id",
        "storyType",
    ],
    "additionalProperties": False
}

BLOCKED_USERS_CHECKSUMS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "visibility": {
            "type": "integer"
        },
    },
    "required": [
        "visibility",
    ],
    "additionalProperties": False
}

CARTE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "carte": {
            "type": "string"
        },
        "beginning": {
            "type": "integer"
        },
        "deadline": {
            "type": "integer"
        },
        "nodeName": {
            "type": ["string", "null"]
        },
        "clientScope": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "adminScope": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "carte",
        "beginning",
        "deadline",
    ],
    "additionalProperties": False
}

CARTE_SET_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "cartesIp": {
            "type": ["string", "null"]
        },
        "cartes": {
            "type": "array",
            "items": CARTE_INFO_SCHEMA
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "cartes",
        "createdAt",
    ],
    "additionalProperties": False
}

CARTE_VERIFICATION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "valid": {
            "type": "boolean"
        },
        "clientName": {
            "type": ["string", "null"]
        },
        "clientScope": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "adminScope": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "errorCode": {
            "type": ["string", "null"]
        },
        "errorMessage": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "valid",
    ],
    "additionalProperties": False
}

CLIENT_REACTION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "negative": {
            "type": "boolean"
        },
        "emoji": {
            "type": "integer"
        },
        "createdAt": {
            "type": "integer"
        },
        "deadline": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "negative",
        "emoji",
        "createdAt",
    ],
    "additionalProperties": False
}

COMMENT_TOTAL_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "total": {
            "type": "integer"
        },
    },
    "required": [
        "total",
    ],
    "additionalProperties": False
}

CONTACT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "nodeSourceUri": {
            "type": ["string", "null"]
        },
        "gender": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "distance": {
            "type": "number"
        },
        "hasFeedSubscriber": {
            "type": ["boolean", "null"]
        },
        "hasFeedSubscription": {
            "type": ["boolean", "null"]
        },
        "hasFriend": {
            "type": ["boolean", "null"]
        },
        "hasFriendOf": {
            "type": ["boolean", "null"]
        },
        "hasBlock": {
            "type": ["boolean", "null"]
        },
        "hasBlockBy": {
            "type": ["boolean", "null"]
        },
        "operations": to_nullable_object_schema(CONTACT_OPERATIONS_SCHEMA),
        "ownerOperations": to_nullable_object_schema(CONTACT_OPERATIONS_SCHEMA),
        "adminOperations": to_nullable_object_schema(CONTACT_OPERATIONS_SCHEMA),
    },
    "required": [
        "nodeName",
        "distance",
    ],
    "additionalProperties": False
}

CONTACT_INFO_ARRAY_SCHEMA = array_schema(CONTACT_INFO_SCHEMA)

CREDENTIALS_CREATED_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "created": {
            "type": "boolean"
        },
        "loginDisabled": {
            "type": ["boolean", "null"]
        },
    },
    "required": [
        "created",
    ],
    "additionalProperties": False
}

DELETE_NODE_STATUS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "requested": {
            "type": "boolean"
        },
    },
    "required": [
        "requested",
    ],
    "additionalProperties": False
}

DOMAIN_AVAILABLE_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": "string"
        },
    },
    "required": [
        "name",
    ],
    "additionalProperties": False
}

DOMAIN_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": "string"
        },
        "nodeId": {
            "type": "string"
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "name",
        "nodeId",
        "createdAt",
    ],
    "additionalProperties": False
}

DOMAIN_INFO_ARRAY_SCHEMA = array_schema(DOMAIN_INFO_SCHEMA)

EMAIL_HINT_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "emailHint": {
            "type": "string"
        },
    },
    "required": [
        "emailHint",
    ],
    "additionalProperties": False
}

FEED_REFERENCE_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "feedName": {
            "type": "string"
        },
        "publishedAt": {
            "type": "integer"
        },
        "pinned": {
            "type": ["boolean", "null"]
        },
        "moment": {
            "type": "integer"
        },
        "storyId": {
            "type": "string"
        },
        "operations": to_nullable_object_schema(STORY_OPERATIONS_SCHEMA),
    },
    "required": [
        "feedName",
        "publishedAt",
        "moment",
        "storyId",
    ],
    "additionalProperties": False
}

FEED_STATUS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "total": {
            "type": "integer"
        },
        "totalPinned": {
            "type": "integer"
        },
        "lastMoment": {
            "type": ["integer", "null"]
        },
        "notViewed": {
            "type": ["integer", "null"]
        },
        "notRead": {
            "type": ["integer", "null"]
        },
        "notViewedMoment": {
            "type": ["integer", "null"]
        },
        "notReadMoment": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "total",
        "totalPinned",
    ],
    "additionalProperties": False
}

FEED_WITH_STATUS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "feedName": {
            "type": "string"
        },
        "notViewed": {
            "type": "integer"
        },
        "notRead": {
            "type": "integer"
        },
        "notViewedMoment": {
            "type": ["integer", "null"]
        },
        "notReadMoment": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "feedName",
        "notViewed",
        "notRead",
    ],
    "additionalProperties": False
}

FRIEND_GROUP_DETAILS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "title": {
            "type": ["string", "null"]
        },
        "addedAt": {
            "type": "integer"
        },
        "operations": to_nullable_object_schema(FRIEND_OPERATIONS_SCHEMA),
    },
    "required": [
        "id",
        "addedAt",
    ],
    "additionalProperties": False
}

FRIEND_GROUP_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "title": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "operations": to_nullable_object_schema(FRIEND_GROUP_OPERATIONS_SCHEMA),
    },
    "required": [
        "id",
        "createdAt",
    ],
    "additionalProperties": False
}

FRIEND_GROUP_INFO_ARRAY_SCHEMA = array_schema(FRIEND_GROUP_INFO_SCHEMA)

FRIEND_GROUPS_FEATURES_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "available": {
            "type": "array",
            "items": FRIEND_GROUP_INFO_SCHEMA
        },
        "memberOf": {
            "type": ["array", "null"],
            "items": FRIEND_GROUP_DETAILS_SCHEMA
        },
    },
    "required": [
        "available",
    ],
    "additionalProperties": False
}

FRIEND_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "contact": to_nullable_object_schema(CONTACT_INFO_SCHEMA),
        "groups": {
            "type": ["array", "null"],
            "items": FRIEND_GROUP_DETAILS_SCHEMA
        },
    },
    "required": [
        "nodeName",
    ],
    "additionalProperties": False
}

FRIEND_INFO_ARRAY_SCHEMA = array_schema(FRIEND_INFO_SCHEMA)

FRIEND_OF_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "remoteNodeName": {
            "type": "string"
        },
        "contact": to_nullable_object_schema(CONTACT_INFO_SCHEMA),
        "groups": {
            "type": ["array", "null"],
            "items": FRIEND_GROUP_DETAILS_SCHEMA
        },
    },
    "required": [
        "remoteNodeName",
    ],
    "additionalProperties": False
}

FRIEND_OF_INFO_ARRAY_SCHEMA = array_schema(FRIEND_OF_INFO_SCHEMA)

FUNDRAISER_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "title": {
            "type": "string"
        },
        "qrCode": {
            "type": ["string", "null"]
        },
        "text": {
            "type": ["string", "null"]
        },
        "href": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "title",
    ],
    "additionalProperties": False
}

GRANT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "scope": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "nodeName",
        "scope",
    ],
    "additionalProperties": False
}

GRANT_INFO_ARRAY_SCHEMA = array_schema(GRANT_INFO_SCHEMA)

KEY_MNEMONIC_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "mnemonic": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "mnemonic",
    ],
    "additionalProperties": False
}

LINK_PREVIEW_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "siteName": {
            "type": ["string", "null"]
        },
        "url": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "description": {
            "type": ["string", "null"]
        },
        "imageHash": {
            "type": ["string", "null"]
        },
        "publishedAt": {
            "type": ["integer", "null"]
        },
        "ownerName": {
            "type": ["string", "null"]
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
    },
    "additionalProperties": False
}

MEDIA_FILE_PREVIEW_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "targetWidth": {
            "type": "integer"
        },
        "hash": {
            "type": "string"
        },
        "path": {
            "type": "string"
        },
        "directPath": {
            "type": ["string", "null"]
        },
        "directPathExpiresAt": {
            "type": ["integer", "null"]
        },
        "mimeType": {
            "type": "string"
        },
        "width": {
            "type": "integer"
        },
        "height": {
            "type": "integer"
        },
        "original": {
            "type": ["boolean", "null"]
        },
    },
    "required": [
        "targetWidth",
        "hash",
        "path",
        "mimeType",
        "width",
        "height",
    ],
    "additionalProperties": False
}

MEDIA_UPLOAD_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "mimeType": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "fileSize": {
            "type": "integer"
        },
        "chunkSize": {
            "type": "integer"
        },
        "uploadedChunks": {
            "type": "array",
            "items": {
                "type": "integer"
            }
        },
        "deadline": {
            "type": "integer"
        },
        "completedAt": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "id",
        "fileSize",
        "chunkSize",
        "uploadedChunks",
        "deadline",
    ],
    "additionalProperties": False
}

NODE_NAME_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": ["string", "null"]
        },
        "operationStatus": {
            "type": ["string", "null"]
        },
        "operationStatusUpdated": {
            "type": ["integer", "null"]
        },
        "operationErrorCode": {
            "type": ["string", "null"]
        },
        "operationErrorMessage": {
            "type": ["string", "null"]
        },
        "storedMnemonic": {
            "type": ["boolean", "null"]
        },
        "operations": to_nullable_object_schema(NODE_NAME_OPERATIONS_SCHEMA),
    },
    "additionalProperties": False
}

NODE_STATUS_IN_RECOMMENDATIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "excluded": {
            "type": "boolean"
        },
    },
    "required": [
        "excluded",
    ],
    "additionalProperties": False
}

PARENT_MEDIA_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": ["string", "null"]
        },
        "mediaId": {
            "type": "string"
        },
        "postingId": {
            "type": "string"
        },
        "commentId": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "mediaId",
        "postingId",
    ],
    "additionalProperties": False
}

PEOPLE_GENERAL_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "feedSubscribersTotal": {
            "type": ["integer", "null"]
        },
        "feedSubscriptionsTotal": {
            "type": ["integer", "null"]
        },
        "friendsTotal": {
            "type": ["object", "null"],
            "patternProperties": {
                "^.*$": {
                    "type": "integer"
                }
            }
        },
        "friendOfsTotal": {
            "type": ["integer", "null"]
        },
        "blockedTotal": {
            "type": ["integer", "null"]
        },
        "blockedByTotal": {
            "type": ["integer", "null"]
        },
        "operations": to_nullable_object_schema(PEOPLE_OPERATIONS_SCHEMA),
    },
    "additionalProperties": False
}

POSTING_FEATURES_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "post": {
            "type": ["boolean", "null"]
        },
        "subjectPresent": {
            "type": "boolean"
        },
        "sourceFormats": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
        "imageFormats": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
        "videoFormats": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "subjectPresent",
        "sourceFormats",
        "imageFormats",
        "videoFormats",
    ],
    "additionalProperties": False
}

POSTING_SOURCE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "nodeSourceUri": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "feedName": {
            "type": "string"
        },
        "postingId": {
            "type": "string"
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "nodeName",
        "feedName",
        "postingId",
        "createdAt",
    ],
    "additionalProperties": False
}

PRIVATE_MEDIA_FILE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "hash": {
            "type": "string"
        },
        "digest": {
            "type": "string"
        },
        "path": {
            "type": "string"
        },
        "directPath": {
            "type": ["string", "null"]
        },
        "directPathExpiresAt": {
            "type": ["integer", "null"]
        },
        "directDownloadPath": {
            "type": ["string", "null"]
        },
        "directDownloadPathExpiresAt": {
            "type": ["integer", "null"]
        },
        "mimeType": {
            "type": "string"
        },
        "width": {
            "type": ["integer", "null"]
        },
        "height": {
            "type": ["integer", "null"]
        },
        "orientation": {
            "type": ["integer", "null"]
        },
        "size": {
            "type": "integer"
        },
        "duration": {
            "type": ["number", "null"]
        },
        "uncompressed": {
            "type": ["boolean", "null"]
        },
        "compressedMediaId": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "textContent": {
            "type": ["string", "null"]
        },
        "previews": {
            "type": ["array", "null"],
            "items": MEDIA_FILE_PREVIEW_INFO_SCHEMA
        },
        "attachment": {
            "type": ["boolean", "null"]
        },
        "malware": {
            "type": ["boolean", "null"]
        },
        "grant": {
            "type": ["string", "null"]
        },
        "grantExpiresAt": {
            "type": ["integer", "null"]
        },
        "operations": to_nullable_object_schema(PRIVATE_MEDIA_FILE_OPERATIONS_SCHEMA),
    },
    "required": [
        "id",
        "hash",
        "digest",
        "path",
        "mimeType",
        "size",
    ],
    "additionalProperties": False
}

PROFILE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "fullName": {
            "type": ["string", "null"]
        },
        "sourceUri": {
            "type": ["string", "null"]
        },
        "gender": {
            "type": ["string", "null"]
        },
        "email": {
            "type": ["string", "null"]
        },
        "emailVerified": {
            "type": ["boolean", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "bioSrc": {
            "type": ["string", "null"]
        },
        "bioSrcFormat": {
            "type": ["string", "null"]
        },
        "bioHtml": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_INFO_SCHEMA),
        "fundraisers": {
            "type": ["array", "null"],
            "items": FUNDRAISER_INFO_SCHEMA
        },
        "operations": to_nullable_object_schema(PROFILE_OPERATIONS_SCHEMA),
    },
    "additionalProperties": False
}

PUBLIC_MEDIA_FILE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "path": {
            "type": "string"
        },
        "directPath": {
            "type": ["string", "null"]
        },
        "directPathExpiresAt": {
            "type": ["integer", "null"]
        },
        "mimeType": {
            "type": ["string", "null"]
        },
        "width": {
            "type": ["integer", "null"]
        },
        "height": {
            "type": ["integer", "null"]
        },
        "orientation": {
            "type": ["integer", "null"]
        },
        "size": {
            "type": "integer"
        },
    },
    "required": [
        "id",
        "path",
        "size",
    ],
    "additionalProperties": False
}

REACTION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "ownerName": {
            "type": ["string", "null"]
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "postingId": {
            "type": ["string", "null"]
        },
        "postingRevisionId": {
            "type": ["string", "null"]
        },
        "commentId": {
            "type": ["string", "null"]
        },
        "commentRevisionId": {
            "type": ["string", "null"]
        },
        "negative": {
            "type": ["boolean", "null"]
        },
        "emoji": {
            "type": ["integer", "null"]
        },
        "moment": {
            "type": ["integer", "null"]
        },
        "createdAt": {
            "type": ["integer", "null"]
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "signature": {
            "type": ["string", "null"]
        },
        "signatureVersion": {
            "type": ["integer", "null"]
        },
        "operations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
        "ownerOperations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
        "seniorOperations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
        "majorOperations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
    },
    "additionalProperties": False
}

REACTION_INFO_ARRAY_SCHEMA = array_schema(REACTION_INFO_SCHEMA)

REACTIONS_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "total": {
            "type": "integer"
        },
        "reactions": {
            "type": "array",
            "items": REACTION_INFO_SCHEMA
        },
    },
    "required": [
        "before",
        "after",
        "total",
        "reactions",
    ],
    "additionalProperties": False
}

REACTION_TOTAL_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "emoji": {
            "type": "integer"
        },
        "total": {
            "type": ["integer", "null"]
        },
        "share": {
            "type": ["number", "null"],
            "minimum": 0,
            "maximum": 1
        },
    },
    "required": [
        "emoji",
    ],
    "additionalProperties": False
}

REACTION_TOTALS_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "entryId": {
            "type": "string"
        },
        "positive": {
            "type": ["array", "null"],
            "items": REACTION_TOTAL_INFO_SCHEMA
        },
        "negative": {
            "type": ["array", "null"],
            "items": REACTION_TOTAL_INFO_SCHEMA
        },
    },
    "required": [
        "entryId",
    ],
    "additionalProperties": False
}

REACTION_TOTALS_INFO_ARRAY_SCHEMA = array_schema(REACTION_TOTALS_INFO_SCHEMA)

RECOMMENDED_POSTING_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "postingId": {
            "type": "string"
        },
        "ownerName": {
            "type": "string"
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "heading": {
            "type": "string"
        },
        "language": {
            "type": ["string", "null"]
        },
        "totalPositiveReactions": {
            "type": "integer"
        },
        "lastDayPositiveReactions": {
            "type": "integer"
        },
        "totalComments": {
            "type": "integer"
        },
        "lastDayComments": {
            "type": "integer"
        },
        "totalSharings": {
            "type": "integer"
        },
        "lastDaySharings": {
            "type": "integer"
        },
        "benefit": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "nodeName",
        "postingId",
        "ownerName",
        "heading",
        "totalPositiveReactions",
        "lastDayPositiveReactions",
        "totalComments",
        "lastDayComments",
        "totalSharings",
        "lastDaySharings",
    ],
    "additionalProperties": False
}

RECOMMENDED_POSTING_INFO_ARRAY_SCHEMA = array_schema(RECOMMENDED_POSTING_INFO_SCHEMA)

REGISTERED_NAME_SECRET_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": "string"
        },
        "mnemonic": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            },
            "minItems": 24,
            "maxItems": 24
        },
        "secret": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "name",
    ],
    "additionalProperties": False
}

REJECTED_REACTIONS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "positive": {
            "type": ["string", "null"]
        },
        "negative": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

RECOMMENDED_NODE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "nodeSourceUri": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "subscribersTotal": {
            "type": "integer"
        },
        "postingsTotal": {
            "type": "integer"
        },
    },
    "required": [
        "nodeName",
        "subscribersTotal",
        "postingsTotal",
    ],
    "additionalProperties": False
}

RECOMMENDED_NODE_INFO_ARRAY_SCHEMA = array_schema(RECOMMENDED_NODE_INFO_SCHEMA)

REMOTE_MEDIA_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "nodeName": {
            "type": "string"
        },
        "mediaId": {
            "type": "string"
        },
        "hash": {
            "type": ["string", "null"]
        },
        "digest": {
            "type": ["string", "null"]
        },
        "mimeType": {
            "type": ["string", "null"]
        },
        "width": {
            "type": ["integer", "null"]
        },
        "height": {
            "type": ["integer", "null"]
        },
        "size": {
            "type": ["integer", "null"]
        },
        "duration": {
            "type": ["number", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "textContent": {
            "type": ["string", "null"]
        },
        "attachment": {
            "type": ["boolean", "null"]
        },
        "grant": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "nodeName",
        "mediaId",
    ],
    "additionalProperties": False
}

REMOTE_POSTING_VERIFICATION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "nodeName": {
            "type": "string"
        },
        "postingId": {
            "type": "string"
        },
        "revisionId": {
            "type": ["string", "null"]
        },
        "status": {
            "type": ["string", "null"]
        },
        "errorCode": {
            "type": ["string", "null"]
        },
        "errorMessage": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "nodeName",
        "postingId",
    ],
    "additionalProperties": False
}

REMOTE_REACTION_VERIFICATION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "nodeName": {
            "type": "string"
        },
        "postingId": {
            "type": "string"
        },
        "reactionOwnerName": {
            "type": "string"
        },
        "status": {
            "type": ["string", "null"]
        },
        "errorCode": {
            "type": ["string", "null"]
        },
        "errorMessage": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "nodeName",
        "postingId",
        "reactionOwnerName",
    ],
    "additionalProperties": False
}

REPLIED_TO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "revisionId": {
            "type": ["string", "null"]
        },
        "name": {
            "type": "string"
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "sourceUri": {
            "type": ["string", "null"]
        },
        "gender": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "heading": {
            "type": ["string", "null"]
        },
        "digest": {
            "type": "string"
        },
    },
    "required": [
        "id",
        "name",
        "digest",
    ],
    "additionalProperties": False
}

RESULT_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "errorCode": {
            "type": "string"
        },
        "message": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "errorCode",
    ],
    "additionalProperties": False
}

SHERIFF_MARK_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "sheriffName": {
            "type": "string"
        },
    },
    "required": [
        "sheriffName",
    ],
    "additionalProperties": False
}

SEARCH_HISTORY_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "query": {
            "type": "string"
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "query",
        "createdAt",
    ],
    "additionalProperties": False
}

SEARCH_HISTORY_INFO_ARRAY_SCHEMA = array_schema(SEARCH_HISTORY_INFO_SCHEMA)

SEARCH_NODE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "nodeSourceUri": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "distance": {
            "type": "number"
        },
    },
    "required": [
        "nodeName",
        "distance",
    ],
    "additionalProperties": False
}

SEARCH_NODE_INFO_ARRAY_SCHEMA = array_schema(SEARCH_NODE_INFO_SCHEMA)

SEARCH_NODE_PAGE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "page": {
            "type": "integer"
        },
        "total": {
            "type": "integer"
        },
        "nodes": {
            "type": "array",
            "items": SEARCH_NODE_INFO_SCHEMA
        },
    },
    "required": [
        "page",
        "total",
        "nodes",
    ],
    "additionalProperties": False
}

SEARCH_REPLIED_TO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "revisionId": {
            "type": ["string", "null"]
        },
        "name": {
            "type": "string"
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "sourceUri": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "heading": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "name",
    ],
    "additionalProperties": False
}

SETTING_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": "string"
        },
        "value": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "name",
    ],
    "additionalProperties": False
}

SETTING_INFO_ARRAY_SCHEMA = array_schema(SETTING_INFO_SCHEMA)

SETTING_VALUE_CHOICE_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "title": {
            "type": "string"
        },
        "value": {
            "type": "string"
        },
    },
    "required": [
        "title",
        "value",
    ],
    "additionalProperties": False
}

SHARING_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "sharingType": {
            "type": "string"
        },
        "remoteNodeName": {
            "type": "string"
        },
        "remoteFullName": {
            "type": ["string", "null"]
        },
        "remoteSourceUri": {
            "type": ["string", "null"]
        },
        "remoteGender": {
            "type": ["string", "null"]
        },
        "remoteAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "remoteFeedName": {
            "type": ["string", "null"]
        },
        "remoteStoryId": {
            "type": ["string", "null"]
        },
        "remoteStoryMoment": {
            "type": ["integer", "null"]
        },
        "remotePostingId": {
            "type": ["string", "null"]
        },
        "postingId": {
            "type": "string"
        },
        "postingRevisionId": {
            "type": ["string", "null"]
        },
        "moment": {
            "type": "integer"
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "id",
        "sharingType",
        "remoteNodeName",
        "postingId",
        "moment",
        "createdAt",
    ],
    "additionalProperties": False
}

SHARINGS_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "total": {
            "type": "integer"
        },
        "sharings": {
            "type": "array",
            "items": SHARING_INFO_SCHEMA
        },
    },
    "required": [
        "before",
        "after",
        "total",
        "sharings",
    ],
    "additionalProperties": False
}

SHERIFF_COMPLAINT_GROUP_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "remoteNodeName": {
            "type": "string"
        },
        "remoteNodeFullName": {
            "type": ["string", "null"]
        },
        "remoteNodeSourceUri": {
            "type": ["string", "null"]
        },
        "remoteFeedName": {
            "type": "string"
        },
        "remotePostingId": {
            "type": ["string", "null"]
        },
        "remotePostingRevisionId": {
            "type": ["string", "null"]
        },
        "remotePostingOwnerName": {
            "type": ["string", "null"]
        },
        "remotePostingOwnerFullName": {
            "type": ["string", "null"]
        },
        "remotePostingOwnerSourceUri": {
            "type": ["string", "null"]
        },
        "remotePostingOwnerGender": {
            "type": ["string", "null"]
        },
        "remotePostingHeading": {
            "type": ["string", "null"]
        },
        "remoteCommentId": {
            "type": ["string", "null"]
        },
        "remoteCommentRevisionId": {
            "type": ["string", "null"]
        },
        "remoteCommentOwnerName": {
            "type": ["string", "null"]
        },
        "remoteCommentOwnerFullName": {
            "type": ["string", "null"]
        },
        "remoteCommentOwnerSourceUri": {
            "type": ["string", "null"]
        },
        "remoteCommentOwnerGender": {
            "type": ["string", "null"]
        },
        "remoteCommentHeading": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "moment": {
            "type": "integer"
        },
        "status": {
            "type": "string"
        },
        "decisionCode": {
            "type": ["string", "null"]
        },
        "decisionDetails": {
            "type": ["string", "null"]
        },
        "decidedAt": {
            "type": ["integer", "null"]
        },
        "anonymous": {
            "type": ["boolean", "null"]
        },
    },
    "required": [
        "id",
        "remoteNodeName",
        "remoteFeedName",
        "createdAt",
        "moment",
        "status",
    ],
    "additionalProperties": False
}

SHERIFF_COMPLAINT_GROUPS_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "groups": {
            "type": "array",
            "items": SHERIFF_COMPLAINT_GROUP_INFO_SCHEMA
        },
        "total": {
            "type": "integer"
        },
        "totalInPast": {
            "type": "integer"
        },
        "totalInFuture": {
            "type": "integer"
        },
    },
    "required": [
        "before",
        "after",
        "groups",
        "total",
        "totalInPast",
        "totalInFuture",
    ],
    "additionalProperties": False
}

SHERIFF_COMPLAINT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "ownerName": {
            "type": "string"
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "group": to_nullable_object_schema(SHERIFF_COMPLAINT_GROUP_INFO_SCHEMA),
        "reasonCode": {
            "type": "string"
        },
        "reasonDetails": {
            "type": ["string", "null"]
        },
        "anonymousRequested": {
            "type": ["boolean", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "id",
        "ownerName",
        "reasonCode",
        "createdAt",
    ],
    "additionalProperties": False
}

SHERIFF_COMPLAINT_INFO_ARRAY_SCHEMA = array_schema(SHERIFF_COMPLAINT_INFO_SCHEMA)

SHERIFF_ORDER_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "delete": {
            "type": ["boolean", "null"]
        },
        "sheriffName": {
            "type": "string"
        },
        "nodeName": {
            "type": "string"
        },
        "nodeFullName": {
            "type": ["string", "null"]
        },
        "nodeSourceUri": {
            "type": ["string", "null"]
        },
        "feedName": {
            "type": "string"
        },
        "postingId": {
            "type": ["string", "null"]
        },
        "postingRevisionId": {
            "type": ["string", "null"]
        },
        "postingOwnerName": {
            "type": ["string", "null"]
        },
        "postingOwnerFullName": {
            "type": ["string", "null"]
        },
        "postingOwnerSourceUri": {
            "type": ["string", "null"]
        },
        "postingOwnerGender": {
            "type": ["string", "null"]
        },
        "postingHeading": {
            "type": ["string", "null"]
        },
        "commentId": {
            "type": ["string", "null"]
        },
        "commentRevisionId": {
            "type": ["string", "null"]
        },
        "commentOwnerName": {
            "type": ["string", "null"]
        },
        "commentOwnerFullName": {
            "type": ["string", "null"]
        },
        "commentOwnerSourceUri": {
            "type": ["string", "null"]
        },
        "commentOwnerGender": {
            "type": ["string", "null"]
        },
        "commentHeading": {
            "type": ["string", "null"]
        },
        "category": {
            "type": "string"
        },
        "reasonCode": {
            "type": ["string", "null"]
        },
        "reasonDetails": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "moment": {
            "type": "integer"
        },
        "signature": {
            "type": "string"
        },
        "signatureVersion": {
            "type": "integer"
        },
        "complaintGroupId": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "sheriffName",
        "nodeName",
        "feedName",
        "category",
        "createdAt",
        "moment",
        "signature",
        "signatureVersion",
    ],
    "additionalProperties": False
}

SHERIFF_ORDERS_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "orders": {
            "type": "array",
            "items": SHERIFF_ORDER_INFO_SCHEMA
        },
        "total": {
            "type": "integer"
        },
        "totalInPast": {
            "type": "integer"
        },
        "totalInFuture": {
            "type": "integer"
        },
    },
    "required": [
        "before",
        "after",
        "orders",
        "total",
        "totalInPast",
        "totalInFuture",
    ],
    "additionalProperties": False
}

STORY_SUMMARY_BLOCKED_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "operations": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
        "period": {
            "type": ["integer", "null"]
        },
    },
    "required": [
        "operations",
    ],
    "additionalProperties": False
}

STORY_SUMMARY_FRIEND_GROUP_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

STORY_SUMMARY_ENTRY_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "ownerName": {
            "type": ["string", "null"]
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "heading": {
            "type": ["string", "null"]
        },
        "sheriffs": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "sheriffMarks": {
            "type": ["array", "null"],
            "items": SHERIFF_MARK_SCHEMA
        },
    },
    "additionalProperties": False
}

STORY_SUMMARY_NODE_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "ownerName": {
            "type": ["string", "null"]
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

STORY_SUMMARY_PAGE_CLICKS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "heading": {
            "type": ["string", "null"]
        },
        "href": {
            "type": "string"
        },
        "clicks": {
            "type": "integer"
        },
    },
    "required": [
        "href",
        "clicks",
    ],
    "additionalProperties": False
}

STORY_SUMMARY_REACTION_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "ownerName": {
            "type": ["string", "null"]
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "emoji": {
            "type": ["integer", "null"]
        },
    },
    "additionalProperties": False
}

STORY_SUMMARY_SHERIFF_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "sheriffName": {
            "type": "string"
        },
        "orderId": {
            "type": ["string", "null"]
        },
        "complaintId": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "sheriffName",
    ],
    "additionalProperties": False
}

SUBSCRIBER_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "type": {
            "type": "string"
        },
        "feedName": {
            "type": ["string", "null"]
        },
        "postingId": {
            "type": ["string", "null"]
        },
        "nodeName": {
            "type": "string"
        },
        "contact": to_nullable_object_schema(CONTACT_INFO_SCHEMA),
        "createdAt": {
            "type": "integer"
        },
        "operations": to_nullable_object_schema(SUBSCRIBER_OPERATIONS_SCHEMA),
        "ownerOperations": to_nullable_object_schema(SUBSCRIBER_OPERATIONS_SCHEMA),
        "adminOperations": to_nullable_object_schema(SUBSCRIBER_OPERATIONS_SCHEMA),
    },
    "required": [
        "id",
        "type",
        "nodeName",
        "createdAt",
    ],
    "additionalProperties": False
}

SUBSCRIBER_INFO_ARRAY_SCHEMA = array_schema(SUBSCRIBER_INFO_SCHEMA)

SUBSCRIPTION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "type": {
            "type": "string"
        },
        "feedName": {
            "type": ["string", "null"]
        },
        "remoteNodeName": {
            "type": "string"
        },
        "contact": to_nullable_object_schema(CONTACT_INFO_SCHEMA),
        "remoteFeedName": {
            "type": ["string", "null"]
        },
        "remotePostingId": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "reason": {
            "type": "string"
        },
        "operations": to_nullable_object_schema(SUBSCRIPTION_OPERATIONS_SCHEMA),
    },
    "required": [
        "id",
        "type",
        "remoteNodeName",
        "createdAt",
        "reason",
    ],
    "additionalProperties": False
}

SUBSCRIPTION_INFO_ARRAY_SCHEMA = array_schema(SUBSCRIPTION_INFO_SCHEMA)

TOKEN_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "token": {
            "type": "string"
        },
        "name": {
            "type": ["string", "null"]
        },
        "permissions": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "createdAt": {
            "type": "integer"
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "lastUsedAt": {
            "type": ["integer", "null"]
        },
        "lastUsedBrowser": {
            "type": ["string", "null"]
        },
        "lastUsedIp": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "token",
        "createdAt",
    ],
    "additionalProperties": False
}

TOKEN_INFO_ARRAY_SCHEMA = array_schema(TOKEN_INFO_SCHEMA)

UPDATE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "important": {
            "type": ["boolean", "null"]
        },
        "description": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

USER_LIST_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": "string"
        },
        "total": {
            "type": "integer"
        },
    },
    "required": [
        "name",
        "total",
    ],
    "additionalProperties": False
}

USER_LIST_ITEM_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "createdAt": {
            "type": "integer"
        },
        "moment": {
            "type": "integer"
        },
    },
    "required": [
        "nodeName",
        "createdAt",
        "moment",
    ],
    "additionalProperties": False
}

USER_LIST_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "listName": {
            "type": "string"
        },
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "items": {
            "type": "array",
            "items": USER_LIST_ITEM_INFO_SCHEMA
        },
        "total": {
            "type": "integer"
        },
        "totalInPast": {
            "type": "integer"
        },
        "totalInFuture": {
            "type": "integer"
        },
    },
    "required": [
        "listName",
        "before",
        "after",
        "items",
        "total",
        "totalInPast",
        "totalInFuture",
    ],
    "additionalProperties": False
}

VERIFICATION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "correct": {
            "type": "boolean"
        },
        "errorCode": {
            "type": ["string", "null"]
        },
        "errorMessage": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "correct",
    ],
    "additionalProperties": False
}

WHO_AM_I_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": ["string", "null"]
        },
        "nodeNameChanging": {
            "type": ["boolean", "null"]
        },
        "fullName": {
            "type": ["string", "null"]
        },
        "sourceUri": {
            "type": ["string", "null"]
        },
        "gender": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "avatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "frozen": {
            "type": ["boolean", "null"]
        },
        "type": {
            "type": ["string", "null"]
        },
    },
    "additionalProperties": False
}

ACTIVITY_REACTION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "remoteNodeName": {
            "type": "string"
        },
        "remoteFullName": {
            "type": ["string", "null"]
        },
        "remoteSourceUri": {
            "type": ["string", "null"]
        },
        "remoteAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "remotePostingId": {
            "type": "string"
        },
        "negative": {
            "type": "boolean"
        },
        "emoji": {
            "type": "integer"
        },
        "createdAt": {
            "type": "integer"
        },
    },
    "required": [
        "remoteNodeName",
        "remotePostingId",
        "negative",
        "emoji",
        "createdAt",
    ],
    "additionalProperties": False
}

ACTIVITY_REACTION_INFO_ARRAY_SCHEMA = array_schema(ACTIVITY_REACTION_INFO_SCHEMA)

BLOCKED_BY_USER_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "blockedOperation": {
            "type": "string"
        },
        "contact": to_nullable_object_schema(CONTACT_INFO_SCHEMA),
        "nodeName": {
            "type": "string"
        },
        "postingId": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "reason": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "blockedOperation",
        "nodeName",
        "createdAt",
    ],
    "additionalProperties": False
}

BLOCKED_BY_USER_INFO_ARRAY_SCHEMA = array_schema(BLOCKED_BY_USER_INFO_SCHEMA)

BLOCKED_USER_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "blockedOperation": {
            "type": "string"
        },
        "nodeName": {
            "type": "string"
        },
        "contact": to_nullable_object_schema(CONTACT_INFO_SCHEMA),
        "entryId": {
            "type": ["string", "null"]
        },
        "entryNodeName": {
            "type": ["string", "null"]
        },
        "entryPostingId": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "reasonSrc": {
            "type": ["string", "null"]
        },
        "reasonSrcFormat": {
            "type": ["string", "null"]
        },
        "reason": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "id",
        "blockedOperation",
        "nodeName",
        "createdAt",
    ],
    "additionalProperties": False
}

BLOCKED_USER_INFO_ARRAY_SCHEMA = array_schema(BLOCKED_USER_INFO_SCHEMA)

BODY_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "subject": {
            "type": ["string", "null"]
        },
        "text": {
            "type": ["string", "null"]
        },
        "linkPreviews": {
            "type": ["array", "null"],
            "items": LINK_PREVIEW_SCHEMA
        },
    },
    "additionalProperties": False
}

CONTACT_WITH_RELATIONSHIPS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "contact": CONTACT_INFO_SCHEMA,
        "subscriber": to_nullable_object_schema(SUBSCRIBER_INFO_SCHEMA),
        "subscription": to_nullable_object_schema(SUBSCRIPTION_INFO_SCHEMA),
        "friend": to_nullable_object_schema(FRIEND_INFO_SCHEMA),
        "friendOf": to_nullable_object_schema(FRIEND_OF_INFO_SCHEMA),
        "blocked": {
            "type": ["array", "null"],
            "items": BLOCKED_USER_INFO_SCHEMA
        },
        "blockedBy": {
            "type": ["array", "null"],
            "items": BLOCKED_BY_USER_INFO_SCHEMA
        },
    },
    "required": [
        "contact",
    ],
    "additionalProperties": False
}

CONTACT_WITH_RELATIONSHIPS_ARRAY_SCHEMA = array_schema(CONTACT_WITH_RELATIONSHIPS_SCHEMA)

FEATURES_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "posting": POSTING_FEATURES_SCHEMA,
        "feedWidth": {
            "type": "integer"
        },
        "friendGroups": to_nullable_object_schema(FRIEND_GROUPS_FEATURES_SCHEMA),
        "ask": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "subscribed": {
            "type": ["boolean", "null"]
        },
    },
    "required": [
        "posting",
        "feedWidth",
    ],
    "additionalProperties": False
}

FEED_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "feedName": {
            "type": "string"
        },
        "title": {
            "type": ["string", "null"]
        },
        "total": {
            "type": "integer"
        },
        "firstCreatedAt": {
            "type": ["integer", "null"]
        },
        "lastCreatedAt": {
            "type": ["integer", "null"]
        },
        "operations": to_nullable_object_schema(FEED_OPERATIONS_SCHEMA),
        "sheriffs": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "sheriffMarks": {
            "type": ["array", "null"],
            "items": SHERIFF_MARK_SCHEMA
        },
    },
    "required": [
        "feedName",
        "total",
    ],
    "additionalProperties": False
}

FEED_INFO_ARRAY_SCHEMA = array_schema(FEED_INFO_SCHEMA)

LINK_PREVIEW_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "siteName": {
            "type": ["string", "null"]
        },
        "url": {
            "type": ["string", "null"]
        },
        "title": {
            "type": ["string", "null"]
        },
        "description": {
            "type": ["string", "null"]
        },
        "image": to_nullable_object_schema(PRIVATE_MEDIA_FILE_INFO_SCHEMA),
        "publishedAt": {
            "type": ["integer", "null"]
        },
    },
    "additionalProperties": False
}

MEDIA_ATTACHMENT_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "media": to_nullable_object_schema(PRIVATE_MEDIA_FILE_INFO_SCHEMA),
        "mediaLeaseId": {
            "type": ["string", "null"]
        },
        "remoteMedia": to_nullable_object_schema(REMOTE_MEDIA_INFO_SCHEMA),
        "postingId": {
            "type": ["string", "null"]
        },
        "embedded": {
            "type": "boolean"
        },
    },
    "required": [
        "embedded",
    ],
    "additionalProperties": False
}

MEDIA_CAPTION_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "mediaId": {
            "type": "string"
        },
        "captionSrc": {
            "type": ["string", "null"]
        },
        "captionSrcFormat": {
            "type": ["string", "null"]
        },
    },
    "required": [
        "mediaId",
    ],
    "additionalProperties": False
}

MEDIA_LEASE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "media": PRIVATE_MEDIA_FILE_INFO_SCHEMA,
    },
    "required": [
        "id",
        "media",
    ],
    "additionalProperties": False
}

POSTING_INFO_SCHEMA: Any = {
    "$id": "urn:moera:node:PostingInfo",
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "revisionId": {
            "type": "string"
        },
        "receiverRevisionId": {
            "type": ["string", "null"]
        },
        "totalRevisions": {
            "type": "integer"
        },
        "receiverName": {
            "type": ["string", "null"]
        },
        "receiverFullName": {
            "type": ["string", "null"]
        },
        "receiverSourceUri": {
            "type": ["string", "null"]
        },
        "receiverGender": {
            "type": ["string", "null"]
        },
        "receiverAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "receiverPostingId": {
            "type": ["string", "null"]
        },
        "parentMedia": to_nullable_object_schema(PARENT_MEDIA_INFO_SCHEMA),
        "ownerName": {
            "type": "string"
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "bodyPreview": {
            "type": ["string", "null"]
        },
        "bodySrc": {
            "type": ["string", "null"]
        },
        "bodySrcHash": {
            "type": "string"
        },
        "bodySrcFormat": {
            "type": ["string", "null"]
        },
        "body": {
            "type": "string"
        },
        "bodyFormat": {
            "type": ["string", "null"]
        },
        "media": {
            "type": ["array", "null"],
            "items": MEDIA_ATTACHMENT_SCHEMA
        },
        "linkedPostings": {
            "type": ["array", "null"],
            "items": {"type": "object", "allOf": [{"$ref": "urn:moera:node:PostingInfo"}]}
        },
        "heading": {
            "type": "string"
        },
        "description": {
            "type": ["string", "null"]
        },
        "updateInfo": to_nullable_object_schema(UPDATE_INFO_SCHEMA),
        "createdAt": {
            "type": "integer"
        },
        "editedAt": {
            "type": ["integer", "null"]
        },
        "deletedAt": {
            "type": ["integer", "null"]
        },
        "earliestPublishedAt": {
            "type": ["integer", "null"]
        },
        "receiverCreatedAt": {
            "type": ["integer", "null"]
        },
        "receiverEditedAt": {
            "type": ["integer", "null"]
        },
        "receiverDeletedAt": {
            "type": ["integer", "null"]
        },
        "receiverPublishedAt": {
            "type": ["integer", "null"]
        },
        "revisionCreatedAt": {
            "type": "integer"
        },
        "receiverRevisionCreatedAt": {
            "type": ["integer", "null"]
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "digest": {
            "type": ["string", "null"]
        },
        "signature": {
            "type": ["string", "null"]
        },
        "signatureVersion": {
            "type": ["integer", "null"]
        },
        "feedReferences": {
            "type": ["array", "null"],
            "items": FEED_REFERENCE_SCHEMA
        },
        "blockedInstants": {
            "type": ["array", "null"],
            "items": BLOCKED_POSTING_INSTANT_INFO_SCHEMA
        },
        "operations": to_nullable_object_schema(POSTING_OPERATIONS_SCHEMA),
        "receiverOperations": to_nullable_object_schema(POSTING_OPERATIONS_SCHEMA),
        "commentOperations": to_nullable_object_schema(COMMENT_OPERATIONS_SCHEMA),
        "reactionOperations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
        "commentReactionOperations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
        "blockedOperations": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "blockedCommentOperations": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "sheriffs": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "sheriffMarks": {
            "type": ["array", "null"],
            "items": SHERIFF_MARK_SCHEMA
        },
        "rejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "commentRejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "clientReaction": to_nullable_object_schema(CLIENT_REACTION_INFO_SCHEMA),
        "reactions": to_nullable_object_schema(REACTION_TOTALS_INFO_SCHEMA),
        "sources": {
            "type": ["array", "null"],
            "items": POSTING_SOURCE_INFO_SCHEMA
        },
        "totalComments": {
            "type": ["integer", "null"]
        },
        "totalSharings": {
            "type": ["integer", "null"]
        },
        "viewCount": {
            "type": ["integer", "null"]
        },
        "recommended": {
            "type": ["boolean", "null"]
        },
        "externalSourceUri": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "id",
        "revisionId",
        "totalRevisions",
        "ownerName",
        "bodySrcHash",
        "body",
        "heading",
        "createdAt",
        "revisionCreatedAt",
    ],
    "additionalProperties": False
}

POSTING_INFO_ARRAY_SCHEMA = array_schema(POSTING_INFO_SCHEMA)

POSTING_REVISION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "receiverId": {
            "type": ["string", "null"]
        },
        "bodyPreview": {
            "type": ["string", "null"]
        },
        "bodySrcHash": {
            "type": "string"
        },
        "bodySrcFormat": {
            "type": ["string", "null"]
        },
        "body": {
            "type": "string"
        },
        "bodyFormat": {
            "type": ["string", "null"]
        },
        "media": {
            "type": ["array", "null"],
            "items": MEDIA_ATTACHMENT_SCHEMA
        },
        "heading": {
            "type": "string"
        },
        "description": {
            "type": ["string", "null"]
        },
        "updateInfo": to_nullable_object_schema(UPDATE_INFO_SCHEMA),
        "createdAt": {
            "type": "integer"
        },
        "deletedAt": {
            "type": ["integer", "null"]
        },
        "receiverCreatedAt": {
            "type": ["integer", "null"]
        },
        "receiverDeletedAt": {
            "type": ["integer", "null"]
        },
        "digest": {
            "type": ["string", "null"]
        },
        "signature": {
            "type": ["string", "null"]
        },
        "signatureVersion": {
            "type": ["integer", "null"]
        },
        "clientReaction": to_nullable_object_schema(CLIENT_REACTION_INFO_SCHEMA),
        "reactions": to_nullable_object_schema(REACTION_TOTALS_INFO_SCHEMA),
    },
    "required": [
        "id",
        "bodySrcHash",
        "body",
        "heading",
        "createdAt",
    ],
    "additionalProperties": False
}

POSTING_REVISION_INFO_ARRAY_SCHEMA = array_schema(POSTING_REVISION_INFO_SCHEMA)

REACTION_CREATED_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "reaction": to_nullable_object_schema(REACTION_INFO_SCHEMA),
        "totals": REACTION_TOTALS_INFO_SCHEMA,
    },
    "required": [
        "totals",
    ],
    "additionalProperties": False
}

SEARCH_ENTRY_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "nodeName": {
            "type": "string"
        },
        "postingId": {
            "type": "string"
        },
        "commentId": {
            "type": ["string", "null"]
        },
        "ownerName": {
            "type": "string"
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "bodyPreview": {
            "type": "string"
        },
        "body": {
            "type": ["string", "null"]
        },
        "bodyFormat": {
            "type": ["string", "null"]
        },
        "heading": {
            "type": "string"
        },
        "imageCount": {
            "type": ["integer", "null"]
        },
        "videoPresent": {
            "type": ["boolean", "null"]
        },
        "attachmentCount": {
            "type": ["integer", "null"]
        },
        "mediaPreview": to_nullable_object_schema(PUBLIC_MEDIA_FILE_INFO_SCHEMA),
        "mediaPreviewNodeName": {
            "type": ["string", "null"]
        },
        "mediaPreviewId": {
            "type": ["string", "null"]
        },
        "mediaPreviewMimeType": {
            "type": ["string", "null"]
        },
        "repliedTo": to_nullable_object_schema(SEARCH_REPLIED_TO_SCHEMA),
        "createdAt": {
            "type": "integer"
        },
        "earliestPublishedAt": {
            "type": ["integer", "null"]
        },
        "operations": to_nullable_object_schema(SEARCH_ENTRY_OPERATIONS_SCHEMA),
        "moment": {
            "type": "integer"
        },
    },
    "required": [
        "nodeName",
        "postingId",
        "ownerName",
        "bodyPreview",
        "heading",
        "createdAt",
        "moment",
    ],
    "additionalProperties": False
}

SEARCH_HASHTAG_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "entries": {
            "type": "array",
            "items": SEARCH_ENTRY_INFO_SCHEMA
        },
    },
    "required": [
        "before",
        "after",
        "entries",
    ],
    "additionalProperties": False
}

SEARCH_TEXT_PAGE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "page": {
            "type": "integer"
        },
        "total": {
            "type": "integer"
        },
        "entries": {
            "type": "array",
            "items": SEARCH_ENTRY_INFO_SCHEMA
        },
    },
    "required": [
        "page",
        "total",
        "entries",
    ],
    "additionalProperties": False
}

SETTING_TYPE_MODIFIERS_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "format": {
            "type": ["string", "null"]
        },
        "min": {
            "type": ["string", "null"]
        },
        "max": {
            "type": ["string", "null"]
        },
        "multiline": {
            "type": ["boolean", "null"]
        },
        "nodeName": {
            "type": ["boolean", "null"]
        },
        "separator": {
            "type": ["string", "null"]
        },
        "never": {
            "type": ["boolean", "null"]
        },
        "always": {
            "type": ["boolean", "null"]
        },
        "items": {
            "type": ["array", "null"],
            "items": SETTING_VALUE_CHOICE_SCHEMA
        },
        "principals": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
    },
    "additionalProperties": False
}

STORY_SUMMARY_DATA_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "node": to_nullable_object_schema(STORY_SUMMARY_NODE_SCHEMA),
        "posting": to_nullable_object_schema(STORY_SUMMARY_ENTRY_SCHEMA),
        "comment": to_nullable_object_schema(STORY_SUMMARY_ENTRY_SCHEMA),
        "comments": {
            "type": ["array", "null"],
            "items": STORY_SUMMARY_ENTRY_SCHEMA
        },
        "totalComments": {
            "type": ["integer", "null"]
        },
        "repliedTo": to_nullable_object_schema(STORY_SUMMARY_ENTRY_SCHEMA),
        "parentPosting": to_nullable_object_schema(STORY_SUMMARY_ENTRY_SCHEMA),
        "reaction": to_nullable_object_schema(STORY_SUMMARY_REACTION_SCHEMA),
        "reactions": {
            "type": ["array", "null"],
            "items": STORY_SUMMARY_REACTION_SCHEMA
        },
        "totalReactions": {
            "type": ["integer", "null"]
        },
        "sharings": {
            "type": ["array", "null"],
            "items": STORY_SUMMARY_NODE_SCHEMA
        },
        "references": {
            "type": ["array", "null"],
            "items": STORY_SUMMARY_ENTRY_SCHEMA
        },
        "totalSharings": {
            "type": ["integer", "null"]
        },
        "feedName": {
            "type": ["string", "null"]
        },
        "subscriptionReason": {
            "type": ["string", "null"]
        },
        "friendGroup": to_nullable_object_schema(STORY_SUMMARY_FRIEND_GROUP_SCHEMA),
        "blocked": to_nullable_object_schema(STORY_SUMMARY_BLOCKED_SCHEMA),
        "sheriff": to_nullable_object_schema(STORY_SUMMARY_SHERIFF_SCHEMA),
        "description": {
            "type": ["string", "null"]
        },
        "clicks": {
            "type": ["array", "null"],
            "items": STORY_SUMMARY_PAGE_CLICKS_SCHEMA
        },
    },
    "additionalProperties": False
}

COMMENT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "ownerName": {
            "type": "string"
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerGender": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "postingId": {
            "type": "string"
        },
        "postingRevisionId": {
            "type": "string"
        },
        "revisionId": {
            "type": "string"
        },
        "totalRevisions": {
            "type": "integer"
        },
        "bodyPreview": {
            "type": ["string", "null"]
        },
        "bodySrc": {
            "type": ["string", "null"]
        },
        "bodySrcHash": {
            "type": "string"
        },
        "bodySrcFormat": {
            "type": ["string", "null"]
        },
        "body": {
            "type": "string"
        },
        "bodyFormat": {
            "type": ["string", "null"]
        },
        "media": {
            "type": ["array", "null"],
            "items": MEDIA_ATTACHMENT_SCHEMA
        },
        "heading": {
            "type": "string"
        },
        "description": {
            "type": ["string", "null"]
        },
        "repliedTo": to_nullable_object_schema(REPLIED_TO_SCHEMA),
        "moment": {
            "type": "integer"
        },
        "createdAt": {
            "type": "integer"
        },
        "editedAt": {
            "type": ["integer", "null"]
        },
        "deletedAt": {
            "type": ["integer", "null"]
        },
        "revisionCreatedAt": {
            "type": "integer"
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "digest": {
            "type": ["string", "null"]
        },
        "signature": {
            "type": ["string", "null"]
        },
        "signatureVersion": {
            "type": ["integer", "null"]
        },
        "premoderating": {
            "type": ["boolean", "null"]
        },
        "operations": to_nullable_object_schema(COMMENT_OPERATIONS_SCHEMA),
        "reactionOperations": to_nullable_object_schema(REACTION_OPERATIONS_SCHEMA),
        "ownerOperations": to_nullable_object_schema(COMMENT_OPERATIONS_SCHEMA),
        "seniorOperations": to_nullable_object_schema(COMMENT_OPERATIONS_SCHEMA),
        "blockedOperations": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "sheriffMarks": {
            "type": ["array", "null"],
            "items": SHERIFF_MARK_SCHEMA
        },
        "rejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "ownerRejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "seniorRejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "clientReaction": to_nullable_object_schema(CLIENT_REACTION_INFO_SCHEMA),
        "seniorReaction": to_nullable_object_schema(CLIENT_REACTION_INFO_SCHEMA),
        "reactions": to_nullable_object_schema(REACTION_TOTALS_INFO_SCHEMA),
        "externalSourceUri": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "id",
        "ownerName",
        "postingId",
        "postingRevisionId",
        "revisionId",
        "totalRevisions",
        "bodySrcHash",
        "body",
        "heading",
        "moment",
        "createdAt",
        "revisionCreatedAt",
    ],
    "additionalProperties": False
}

COMMENT_REVISION_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "postingRevisionId": {
            "type": "string"
        },
        "bodyPreview": {
            "type": ["string", "null"]
        },
        "bodySrcHash": {
            "type": "string"
        },
        "bodySrcFormat": {
            "type": ["string", "null"]
        },
        "body": {
            "type": "string"
        },
        "bodyFormat": {
            "type": ["string", "null"]
        },
        "media": {
            "type": ["array", "null"],
            "items": MEDIA_ATTACHMENT_SCHEMA
        },
        "heading": {
            "type": "string"
        },
        "description": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "deletedAt": {
            "type": ["integer", "null"]
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "digest": {
            "type": ["string", "null"]
        },
        "signature": {
            "type": ["string", "null"]
        },
        "signatureVersion": {
            "type": ["integer", "null"]
        },
        "clientReaction": to_nullable_object_schema(CLIENT_REACTION_INFO_SCHEMA),
        "reactions": to_nullable_object_schema(REACTION_TOTALS_INFO_SCHEMA),
    },
    "required": [
        "id",
        "postingRevisionId",
        "bodySrcHash",
        "body",
        "heading",
        "createdAt",
    ],
    "additionalProperties": False
}

COMMENT_REVISION_INFO_ARRAY_SCHEMA = array_schema(COMMENT_REVISION_INFO_SCHEMA)

COMMENTS_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "comments": {
            "type": "array",
            "items": COMMENT_INFO_SCHEMA
        },
        "total": {
            "type": "integer"
        },
        "totalInPast": {
            "type": "integer"
        },
        "totalInFuture": {
            "type": "integer"
        },
    },
    "required": [
        "before",
        "after",
        "comments",
        "total",
        "totalInPast",
        "totalInFuture",
    ],
    "additionalProperties": False
}

DRAFT_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "draftType": {
            "type": "string"
        },
        "receiverName": {
            "type": "string"
        },
        "receiverPostingId": {
            "type": ["string", "null"]
        },
        "receiverCommentId": {
            "type": ["string", "null"]
        },
        "repliedToId": {
            "type": ["string", "null"]
        },
        "createdAt": {
            "type": "integer"
        },
        "editedAt": {
            "type": ["integer", "null"]
        },
        "deadline": {
            "type": ["integer", "null"]
        },
        "ownerFullName": {
            "type": ["string", "null"]
        },
        "ownerSourceUri": {
            "type": ["string", "null"]
        },
        "ownerAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "rejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "commentRejectedReactions": to_nullable_object_schema(REJECTED_REACTIONS_SCHEMA),
        "bodySrc": {
            "type": ["string", "null"]
        },
        "bodySrcFormat": {
            "type": ["string", "null"]
        },
        "body": {
            "type": "string"
        },
        "bodyFormat": {
            "type": ["string", "null"]
        },
        "media": {
            "type": ["array", "null"],
            "items": MEDIA_ATTACHMENT_SCHEMA
        },
        "mediaCaptions": {
            "type": ["array", "null"],
            "items": MEDIA_CAPTION_SCHEMA
        },
        "heading": {
            "type": "string"
        },
        "publishAt": {
            "type": ["integer", "null"]
        },
        "updateInfo": to_nullable_object_schema(UPDATE_INFO_SCHEMA),
        "operations": to_nullable_object_schema(POSTING_OPERATIONS_SCHEMA),
        "commentOperations": to_nullable_object_schema(COMMENT_OPERATIONS_SCHEMA),
    },
    "required": [
        "id",
        "draftType",
        "receiverName",
        "createdAt",
        "body",
        "heading",
    ],
    "additionalProperties": False
}

DRAFT_INFO_ARRAY_SCHEMA = array_schema(DRAFT_INFO_SCHEMA)

SETTING_META_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "name": {
            "type": "string"
        },
        "type": {
            "type": "string"
        },
        "defaultValue": {
            "type": ["string", "null"]
        },
        "privileged": {
            "type": ["boolean", "null"]
        },
        "title": {
            "type": "string"
        },
        "modifiers": to_nullable_object_schema(SETTING_TYPE_MODIFIERS_SCHEMA),
    },
    "required": [
        "name",
        "type",
        "title",
    ],
    "additionalProperties": False
}

SETTING_META_INFO_ARRAY_SCHEMA = array_schema(SETTING_META_INFO_SCHEMA)

STORY_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string"
        },
        "feedName": {
            "type": "string"
        },
        "storyType": {
            "type": "string"
        },
        "createdAt": {
            "type": "integer"
        },
        "publishedAt": {
            "type": "integer"
        },
        "pinned": {
            "type": ["boolean", "null"]
        },
        "moment": {
            "type": "integer"
        },
        "viewed": {
            "type": ["boolean", "null"]
        },
        "read": {
            "type": ["boolean", "null"]
        },
        "satisfied": {
            "type": ["boolean", "null"]
        },
        "summaryNodeName": {
            "type": ["string", "null"]
        },
        "summaryFullName": {
            "type": ["string", "null"]
        },
        "summarySourceUri": {
            "type": ["string", "null"]
        },
        "summaryAvatar": to_nullable_object_schema(AVATAR_IMAGE_SCHEMA),
        "summary": {
            "type": ["string", "null"]
        },
        "summaryData": to_nullable_object_schema(STORY_SUMMARY_DATA_SCHEMA),
        "posting": to_nullable_object_schema(POSTING_INFO_SCHEMA),
        "postingId": {
            "type": ["string", "null"]
        },
        "comment": to_nullable_object_schema(COMMENT_INFO_SCHEMA),
        "commentId": {
            "type": ["string", "null"]
        },
        "remoteNodeName": {
            "type": ["string", "null"]
        },
        "remoteFullName": {
            "type": ["string", "null"]
        },
        "remoteSourceUri": {
            "type": ["string", "null"]
        },
        "remoteStoryMoment": {
            "type": ["integer", "null"]
        },
        "remotePostingId": {
            "type": ["string", "null"]
        },
        "remoteCommentId": {
            "type": ["string", "null"]
        },
        "remoteMediaId": {
            "type": ["string", "null"]
        },
        "operations": to_nullable_object_schema(STORY_OPERATIONS_SCHEMA),
        "externalSourceUri": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
    },
    "required": [
        "id",
        "feedName",
        "storyType",
        "createdAt",
        "publishedAt",
        "moment",
    ],
    "additionalProperties": False
}

STORY_INFO_ARRAY_SCHEMA = array_schema(STORY_INFO_SCHEMA)

COMMENT_CREATED_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "comment": COMMENT_INFO_SCHEMA,
        "total": {
            "type": "integer"
        },
    },
    "required": [
        "comment",
        "total",
    ],
    "additionalProperties": False
}

FEED_SLICE_INFO_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "before": {
            "type": "integer"
        },
        "after": {
            "type": "integer"
        },
        "stories": {
            "type": "array",
            "items": STORY_INFO_SCHEMA
        },
        "totalInPast": {
            "type": "integer"
        },
        "totalInFuture": {
            "type": "integer"
        },
    },
    "required": [
        "before",
        "after",
        "stories",
        "totalInPast",
        "totalInFuture",
    ],
    "additionalProperties": False
}

PUSH_CONTENT_SCHEMA: Any = {
    "type": "object",
    "properties": {
        "type": {
            "type": "string"
        },
        "id": {
            "type": ["string", "null"]
        },
        "story": to_nullable_object_schema(STORY_INFO_SCHEMA),
        "feedStatus": to_nullable_object_schema(FEED_WITH_STATUS_SCHEMA),
    },
    "required": [
        "type",
    ],
    "additionalProperties": False
}

PUSH_CONTENT_ARRAY_SCHEMA = array_schema(PUSH_CONTENT_SCHEMA)

# ScimReplaceUserRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schemas** | **Vec<String>** | Must include `urn:ietf:params:scim:schemas:core:2.0:User` | 
**active** | Option<**bool**> | Whether the user should be a member of the organization | [optional]
**roles** | Option<**Vec<String>**> | Organization role to apply. Only the first entry is used. One of OWNER, ADMIN, MEMBER, VIEWER, NONE, AI_GATEWAY. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



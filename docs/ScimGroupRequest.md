# ScimGroupRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schemas** | Option<**Vec<String>**> |  | [optional]
**display_name** | **String** |  | 
**external_id** | Option<**String**> | Identifier of the group in the identity provider. Unique within the organization. | [optional]
**members** | Option<[**Vec<models::ScimGroupMemberReference>**](ScimGroupMemberReference.md)> | Users to add to the group. Each user must be a member of the organization. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ScimUser

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schemas** | **Vec<String>** |  | 
**id** | **String** |  | 
**user_name** | **String** |  | 
**display_name** | Option<**String**> |  | [optional]
**active** | **bool** | Always true for a returned organization member, false only in the response to a request that deactivated the user | 
**name** | [**models::ScimName**](ScimName.md) |  | 
**emails** | [**Vec<models::ScimEmail>**](ScimEmail.md) |  | 
**meta** | [**models::UserMeta**](UserMeta.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



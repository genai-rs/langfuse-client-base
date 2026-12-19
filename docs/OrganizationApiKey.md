# OrganizationApiKey

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**created_at** | **jiff::Timestamp** |  | 
**expires_at** | Option<**jiff::Timestamp**> | Expiration timestamp. Null if the key does not expire. | [optional]
**last_used_at** | Option<**jiff::Timestamp**> |  | [optional]
**name** | Option<**String**> | Name of the API key. Contains the same value as note; null if no name was provided. | [optional]
**note** | Option<**String**> | Deprecated alias for name. Contains the same value as name. | [optional]
**public_key** | **String** |  | 
**display_secret_key** | **String** |  | 
**role** | Option<**String**> | Permission set assigned to the API key, such as ADMIN or LEGACY_ORGANIZATION_API_KEY. Null if the key does not have exactly one permission set. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



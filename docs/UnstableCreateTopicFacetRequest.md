# UnstableCreateTopicFacetRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **String** | Use 1–128 letters (A–Z, a–z), digits, underscores or hyphens. Reuse this id with the same payload, project, API key and operation within 24 hours to replay a request. A different payload returns 409. | 
**name** | **String** |  | 
**description** | Option<**String**> | Up to 500 characters. Defaults to an empty string. | [optional]
**prompt** | **String** | Instructions for summarizing a trace, 10–10,000 characters. | 
**output_definition** | Option<[**models::UnstableTopicFacetOutputDefinitionInput**](UnstableTopicFacetOutputDefinitionInput.md)> |  | [optional]
**output_config** | Option<[**models::UnstableTopicFacetOutputConfigInput**](UnstableTopicFacetOutputConfigInput.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



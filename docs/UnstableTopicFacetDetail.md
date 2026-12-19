# UnstableTopicFacetDetail

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**name** | **String** |  | 
**description** | **String** |  | 
**is_built_in** | **bool** |  | 
**active** | **bool** | Whether a live map runs the facet. | 
**live_map_ids** | **Vec<String>** | Prefixed ids (`live_<id>`) of the live maps that include this facet. | 
**version** | **i64** | Latest facet version. | 
**prompt** | **String** | Prompt of the latest facet version. | 
**url** | **String** |  | 
**revision** | **String** | Opaque token for the next edit. Can change without a new facet version. | 
**output_definition** | [**models::UnstableTopicFacetOutputDefinition**](UnstableTopicFacetOutputDefinition.md) |  | 
**output_config** | [**models::UnstableTopicFacetOutputConfig**](UnstableTopicFacetOutputConfig.md) |  | 
**automatic_processing** | **bool** | Whether automatic processing is on for the project. False if Topics model setup is incomplete. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# UnstableTopicWithStatus

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**stable_id** | **String** | Stable topic id, kept across map updates. | 
**version_id** | **String** | Id of this topic version. | 
**name** | **String** |  | 
**description** | **String** |  | 
**facet** | [**models::UnstableTopicFacetRef**](UnstableTopicFacetRef.md) |  | 
**map_id** | **String** | Prefixed id of the map (`live_<id>` or `snapshot_<id>`). | 
**map_kind** | [**models::UnstableTopicMapKind**](UnstableTopicMapKind.md) |  | 
**map_name** | **String** | Name of the map. | 
**clustering_run_id** | **String** | Id of the serving clustering run that contains this topic. | 
**trace_count** | **i64** | Traces in the window whose current result for this map and facet is this topic. | 
**in_current_map** | **bool** | Always true; retired topics are not returned. | 
**window** | [**models::UnstableTopicWindow**](UnstableTopicWindow.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



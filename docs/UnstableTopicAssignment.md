# UnstableTopicAssignment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trace_id** | **String** |  | 
**timestamp** | **jiff::Timestamp** | Trace start time. | 
**facet_id** | **String** |  | 
**facet_name** | **String** |  | 
**facet_version** | **i64** |  | 
**map_id** | **String** | Prefixed id of the map (`live_<id>` or `snapshot_<id>`) that produced this assignment. | 
**map_kind** | [**models::UnstableTopicMapKind**](UnstableTopicMapKind.md) |  | 
**map_name** | **String** | Name of the map. | 
**clustering_run_id** | Option<**String**> | Id of the clustering run that assigned the trace. | [optional]
**status** | [**models::UnstableTopicAssignmentStatus**](UnstableTopicAssignmentStatus.md) |  | 
**topic** | Option<[**models::UnstableTopicAssignmentTopic**](UnstableTopicAssignmentTopic.md)> |  | [optional]
**created_at** | **jiff::Timestamp** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



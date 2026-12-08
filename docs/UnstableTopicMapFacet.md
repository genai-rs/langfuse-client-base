# UnstableTopicMapFacet

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**facet_id** | **String** |  | 
**facet_name** | **String** |  | 
**facet_version** | **i64** |  | 
**clustering_run_id** | Option<**String**> | Serving clustering run id for this map and facet. Null before the first completed run. | [optional]
**outcome** | Option<**String**> | Facet execution outcome (snapshots only; null for live maps). | [optional]
**completed_at** | Option<**jiff::Timestamp**> | When the serving clustering run completed. | [optional]
**topic_count** | **i64** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



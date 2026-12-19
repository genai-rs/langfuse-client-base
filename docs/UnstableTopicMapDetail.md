# UnstableTopicMapDetail

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | Prefixed map identifier (`live_<id>` for a live map or `snapshot_<id>` for a snapshot). | 
**kind** | [**models::UnstableTopicMapKind**](UnstableTopicMapKind.md) |  | 
**name** | **String** |  | 
**enabled** | Option<**bool**> | Whether automatic processing is enabled (live maps only; null for snapshots). | [optional]
**status** | Option<**String**> | Execution status (snapshots only; null for live maps). | [optional]
**filter** | [**Vec<models::EvaluationRuleReadFilter>**](EvaluationRuleReadFilter.md) | Observation/trace filter that selects the map's traces, returned verbatim. | 
**sampling** | Option<**f64**> | Fraction of matching traces processed (live maps only; null for snapshots). | [optional]
**window** | Option<[**models::UnstableTopicWindow**](UnstableTopicWindow.md)> |  | [optional]
**facet_ids** | **Vec<String>** | Facets included in the map. | 
**last_refit_at** | Option<**jiff::Timestamp**> | Timestamp of the most recent completed refit across this live map's facets (live maps only; null for snapshots). | [optional]
**created_at** | Option<**jiff::Timestamp**> |  | [optional]
**updated_at** | **jiff::Timestamp** |  | 
**facets** | [**Vec<models::UnstableTopicMapFacet>**](UnstableTopicMapFacet.md) | Per-facet serving clustering run status and topic counts for this map. | 
**url** | **String** |  | 
**revision** | **String** | Opaque token for the next update or deletion. | 
**automatic_processing** | **bool** | Project-wide automatic processing setting, independent of the map's `enabled` flag. False if Topics model setup is incomplete. | 
**refresh** | [**models::UnstableTopicMapRefresh**](UnstableTopicMapRefresh.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



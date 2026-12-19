# UnstableCreateTopicMapRequestUnstableCreateSnapshotTopicMapRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **String** | Use 1–128 letters (A–Z, a–z), digits, underscores or hyphens. Reuse this id with the same payload, project, API key and operation within 24 hours to replay a request. A different payload returns 409. | 
**name** | **String** |  | 
**filter** | [**Vec<models::EvaluationRuleFilter>**](EvaluationRuleFilter.md) | Up to 100 trace-compatible conditions, all of which must match the same observation. Use `[]` to match all traces. For example, to select support traces, use `[{\"column\":\"traceName\",\"type\":\"stringOptions\",\"operator\":\"any of\",\"value\":[\"support\"]}]`. | 
**window** | [**models::UnstableTopicWindow**](UnstableTopicWindow.md) |  | 
**facets** | [**Vec<models::UnstableTopicFacetVersion>**](UnstableTopicFacetVersion.md) | Saved versions of 1–50 distinct facets to pin. | 
**summarize** | Option<[**models::UnstableTopicSnapshotSummarize**](UnstableTopicSnapshotSummarize.md)> |  | [optional]
**kind** | **Kind** |  (enum: snapshot) | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



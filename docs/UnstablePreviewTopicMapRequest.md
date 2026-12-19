# UnstablePreviewTopicMapRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**window** | [**models::UnstableTopicWindow**](UnstableTopicWindow.md) |  | 
**filter** | [**Vec<models::EvaluationRuleFilter>**](EvaluationRuleFilter.md) | Up to 100 trace-compatible conditions, all of which must match the same observation. Use `[]` to match all traces. For example, to select support traces, use `[{\"column\":\"traceName\",\"type\":\"stringOptions\",\"operator\":\"any of\",\"value\":[\"support\"]}]`. | 
**sampling** | Option<**f64**> | Fraction of matching traces to sample deterministically, greater than 0 and at most 1. Defaults to 1. | [optional]
**sample_limit** | Option<**i64**> | Maximum number of example trace references (1–10). Requires trace read access. Omit for counts only. | [optional]
**facets** | Option<[**Vec<models::UnstableTopicFacetVersion>**](UnstableTopicFacetVersion.md)> | Saved versions of 1–50 distinct facets to check for reusable summaries. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



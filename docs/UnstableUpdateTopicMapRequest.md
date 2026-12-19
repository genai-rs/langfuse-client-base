# UnstableUpdateTopicMapRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**if_revision** | **String** |  | 
**name** | Option<**String**> |  | [optional]
**filter** | Option<[**Vec<models::EvaluationRuleFilter>**](EvaluationRuleFilter.md)> | Up to 100 trace-compatible conditions, all of which must match the same observation. Use `[]` to match all traces. For example, to select support traces, use `[{\"column\":\"traceName\",\"type\":\"stringOptions\",\"operator\":\"any of\",\"value\":[\"support\"]}]`. | [optional]
**sampling** | Option<**f64**> | Fraction of matching traces to process, greater than 0 and at most 1. | [optional]
**enabled** | Option<**bool**> |  | [optional]
**facet_ids** | Option<**Vec<String>**> | Complete replacement list of 1–50 distinct saved facet ids. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



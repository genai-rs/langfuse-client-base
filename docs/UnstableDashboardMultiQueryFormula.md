# UnstableDashboardMultiQueryFormula

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**label** | **String** | Set to an empty string to display the formula expression with the current series names. References in the stored expression use query and metric IDs. | 
**expression** | **String** | Arithmetic on queryId.metricId references from this chart, numeric literals, and parentheses. Null or missing operands and division by zero have no value. | 
**format** | [**models::UnstableDashboardMultiQueryFormulaFormat**](UnstableDashboardMultiQueryFormulaFormat.md) |  | 
**hidden** | Option<**bool**> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# UnstableDashboardMultiQueryTabSource

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**label** | **String** |  | 
**view** | [**models::UnstableWidgetQueryView**](UnstableWidgetQueryView.md) |  | 
**metrics** | [**Vec<models::UnstableDashboardMultiQueryTabMetric>**](UnstableDashboardMultiQueryTabMetric.md) |  | 
**dimensions** | [**Vec<models::UnstableDashboardWidgetDimension>**](UnstableDashboardWidgetDimension.md) |  | 
**filters** | [**Vec<models::UnstableDashboardWidgetFilter>**](UnstableDashboardWidgetFilter.md) |  | 
**order_by** | Option<[**Vec<models::UnstableDashboardMultiQueryOrder>**](UnstableDashboardMultiQueryOrder.md)> |  | [optional]
**hidden** | Option<**bool**> | Keep the source available for formulas without plotting its metrics. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



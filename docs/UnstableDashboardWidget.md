# UnstableDashboardWidget

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revision** | Option<**i64**> | Optimistic edit revision. Classic widgets begin at zero. | [optional]
**id** | **String** |  | 
**created_at** | **jiff::Timestamp** |  | 
**updated_at** | **jiff::Timestamp** |  | 
**name** | **String** |  | 
**description** | **String** |  | 
**definition** | Option<[**models::UnstableWidgetDefinition**](UnstableWidgetDefinition.md)> |  | [optional]
**invalid** | Option<**bool**> |  | [optional]
**view** | [**models::UnstableDashboardWidgetViewWithLegacy**](UnstableDashboardWidgetViewWithLegacy.md) |  | 
**chart_type** | [**models::UnstableDashboardWidgetChartType**](UnstableDashboardWidgetChartType.md) |  | 
**dimensions** | [**Vec<models::UnstableDashboardWidgetDimension>**](UnstableDashboardWidgetDimension.md) |  | 
**metrics** | [**Vec<models::UnstableDashboardWidgetMetric>**](UnstableDashboardWidgetMetric.md) |  | 
**filters** | [**Vec<models::UnstableDashboardWidgetFilter>**](UnstableDashboardWidgetFilter.md) |  | 
**chart_config** | [**models::UnstableDashboardWidgetChartConfig**](UnstableDashboardWidgetChartConfig.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



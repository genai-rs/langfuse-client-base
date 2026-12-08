# OrganizationModel

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**scope** | [**models::ModelScope**](ModelScope.md) |  | 
**model_name** | **String** | Name of the model. Unique within the organization. | 
**match_pattern** | **String** | Postgres regex matched against the `model` of an observation. | 
**pricing_tiers** | [**Vec<models::PricingTier>**](PricingTier.md) | Pricing tiers, ordered by priority. | 
**created_at** | **jiff::Timestamp** |  | 
**updated_at** | **jiff::Timestamp** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# UpsertOrganizationModelRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model_name** | **String** | Name of the model, at most 255 characters and not blank. Identifies the model to create or replace, matched exactly, including case and surrounding whitespace. | 
**match_pattern** | **String** | Postgres regex matched against the `model` of an observation, at most 1,000 characters. Anchor it, for example `(?i)^(openai/)?gpt-4o$`. | 
**pricing_tiers** | [**Vec<models::PricingTierInput>**](PricingTierInput.md) | At most 50 tiers. Exactly one tier is the default, with `priority: 0` and no conditions; every other tier has at least one condition. Every tier prices the same usage keys as the default tier, at most 100 keys per tier.  Prices are in USD per single unit of the usage key, for example `{\"input\": 0.0000027}` is $2.70 per million input tokens. Usage keys must match the usage-detail keys observations are ingested with; usage without a price for its key stays unpriced. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



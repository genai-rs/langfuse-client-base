# EvaluatorVersionDecisionModelEvaluatorVersion

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | Stable identifier of this evaluator version. | 
**version** | **i64** | Monotonically increasing evaluator version number. | 
**created_at** | **jiff::Timestamp** | Timestamp when this evaluator version was created. | 
**created_by** | [**models::Creator**](Creator.md) |  | 
**r#type** | **Type** |  (enum: decision_model) | 
**questions** | [**Vec<models::DecisionModelQuestion>**](DecisionModelQuestion.md) | Typed questions answered during evaluation. | 
**variables** | **Vec<String>** | State keys available to the questions and evaluation-rule mappings. | 
**variable_mapping** | [**Vec<models::PromptVariableMappingRead>**](PromptVariableMappingRead.md) | Default mapping from observation or trace data to state keys. | 
**model_config** | [**models::EvaluatorModelConfig**](EvaluatorModelConfig.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



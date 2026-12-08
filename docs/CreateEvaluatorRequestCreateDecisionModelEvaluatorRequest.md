# CreateEvaluatorRequestCreateDecisionModelEvaluatorRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** | Human-readable evaluator name. Names are not identifiers and do not need to be unique. | 
**description** | Option<**String**> | Optional human-readable evaluator description. | [optional]
**r#type** | **Type** |  (enum: decision_model) | 
**questions** | [**Vec<models::DecisionModelQuestion>**](DecisionModelQuestion.md) | Between 1 and 50 typed questions. Question ids and score names must be unique. | 
**model_config** | [**models::EvaluatorModelConfig**](EvaluatorModelConfig.md) |  | 
**variable_mapping** | [**Vec<models::PromptVariableMappingInput>**](PromptVariableMappingInput.md) | At least one mapping from observation or trace data to a state key. Each `variable` is a state key that starts with a letter or underscore and contains only letters, digits, and underscores. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



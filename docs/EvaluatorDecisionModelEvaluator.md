# EvaluatorDecisionModelEvaluator

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | Stable identifier of this evaluator across all versions. | 
**name** | **String** | Human-readable evaluator name. Names are not identifiers and do not need to be unique. | 
**description** | Option<**String**> | Optional human-readable evaluator description. | 
**created_by** | [**models::Creator**](Creator.md) |  | 
**status** | [**models::EvaluatorStatus**](EvaluatorStatus.md) |  | 
**paused_at** | Option<**jiff::Timestamp**> | Timestamp when the evaluator was paused, otherwise `null`. | 
**paused_reason** | Option<**String**> | Machine-readable reason when `status=paused`, otherwise `null`. | 
**paused_message** | Option<**String**> | Human-readable explanation when `status=paused`, otherwise `null`. | 
**evaluation_rule_assignments** | [**Vec<models::EvaluationRuleAssignment>**](EvaluationRuleAssignment.md) | All evaluation-rule assignments, including legacy ones, in newest-assignment-first order. Rule-specific mappings are exposed as `variableMappingOverride`; inherited defaults are omitted. | 
**created_at** | **jiff::Timestamp** | Timestamp when the evaluator was created. | 
**updated_at** | **jiff::Timestamp** | Timestamp when the evaluator was last updated. | 
**version_id** | **String** | Stable identifier of the latest evaluator version. | 
**version** | **i64** | Monotonically increasing latest evaluator version number. | 
**version_created_at** | **jiff::Timestamp** | Timestamp when the latest evaluator version was created. | 
**version_created_by** | [**models::Creator**](Creator.md) |  | 
**r#type** | **Type** |  (enum: decision_model) | 
**questions** | [**Vec<models::DecisionModelQuestion>**](DecisionModelQuestion.md) | Typed questions answered by the latest evaluator version. | 
**variables** | **Vec<String>** | State keys available to the questions and evaluation-rule mappings. | 
**variable_mapping** | [**Vec<models::PromptVariableMappingRead>**](PromptVariableMappingRead.md) | Default mapping from observation or trace data to state keys for the latest version. | 
**model_config** | [**models::EvaluatorModelConfig**](EvaluatorModelConfig.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



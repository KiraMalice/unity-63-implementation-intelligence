# CR-10 Registering a tool with another package (capability/extension points)

Status: SOURCE_DERIVED_UNTESTED (assistant CapabilityRegistry pattern traced; live registration experiment blocked —
ai.assistant requires account/services).
Target: Unity 6000.3.28f1; packages: ai.assistant 2.23.0-pre.2, dt.app-ui 2.2.4 (AIAgentExtension).

## Pattern (assistant-grounded)
1. Tools are FunctionsObject entries in ToolRegistry.FunctionToolbox with FunctionDefinition (FunctionId, schema).
2. At domain load, each definition is converted (ToFunctionsObject) and registered with
   Unity.AI.Assistant.Backend.CapabilityRegistry.RegisterFunction (AssistantProtocolInitializer.cs:54-70).
3. An exclusion list controls which tools are exposed in a given context (24 IDs excluded in the initializer) —
   context-dependent capability exposure is a real pattern, not an accident.
4. dt.app-ui ships AIAgentExtension.cs (InitializeOnLoad) — UI Toolkit surfaces also expose agent extension points.

## Guidance
- Design tool IDs as stable contracts; exclusions are configuration, not code deletion.
- Verify registration with a live Editor when services permit; otherwise mark behavior UNKNOWN.

## Blocker record
- Live verification blocked: package not installed in validation project (requires Unity account/services; Restricted).

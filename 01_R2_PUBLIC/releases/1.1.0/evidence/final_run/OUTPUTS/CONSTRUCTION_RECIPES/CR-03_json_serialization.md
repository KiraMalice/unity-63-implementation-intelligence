# CR-03 JSON serialization with the bundled Newtonsoft package

Status: TESTED — equivalent fixture executed: EXP-04 Newtonsoft_Json_RoundTrip_Via_Installed_Assembly (2026-12-22).
Target: Unity 6000.3.28f1; package com.unity.nuget.newtonsoft-json 3.2.2.

## Goal
Serialize/deserialize project tooling data with the package already used by corpus packages (ai.assistant declares it).

## Verified pattern
1. Add package com.unity.nuget.newtonsoft-json (version 3.2.2 matches corpus scope).
2. Reference the Newtonsoft.Json assembly in your asmdef (it is a precompiled/nuget-backed assembly; reference by name).
3. JsonConvert.SerializeObject(obj) / DeserializeObject<T>(json, options). The SerializeObject(object) overload
   existence was verified live.
4. For Unity-object-safe persistence prefer JsonUtility or the jsonserialize module; Newtonsoft does not honor
   Unity's serialization rules (no HideInInspector respect, no asset references by GUID) — document this boundary.

## Failure cases
- Polymorphic deserialization needs SerializeBinder; missing [Serializable] on nested types silently drops fields.
- Version note: corpus scope 3.2.2 vs ai.assistant-declared 3.2.1 — resolved version is the scope version.

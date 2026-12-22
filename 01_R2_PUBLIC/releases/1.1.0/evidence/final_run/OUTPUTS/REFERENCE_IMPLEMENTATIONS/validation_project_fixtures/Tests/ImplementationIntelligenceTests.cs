using System;
using System.IO;
using System.Linq;
using System.Threading;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

namespace FinalImplIntel.Experiments.Tests
{
    public class TestAsset : ScriptableObject { public int value; }

    public static class ReflectionHelper
    {
        public static Type FindType(string typeName)
        {
            foreach (var asm in AppDomain.CurrentDomain.GetAssemblies())
            {
                var t = asm.GetType(typeName);
                if (t != null) return t;
            }
            return null;
        }
    }

    public class ImplementationIntelligenceTests
    {
        [Test]
        public void ScriptableObject_CreateAsset_Guid_Stable_Across_Reimport()
        {
            var path = "Assets/Experiments/TempGuidTest.asset";
            var so = ScriptableObject.CreateInstance<TestAsset>();
            so.value = 42;
            AssetDatabase.CreateAsset(so, path);
            AssetDatabase.SaveAssets();
            var guid1 = AssetDatabase.AssetPathToGUID(path);
            Assert.That(guid1, Is.Not.Null.And.Not.Empty);
            AssetDatabase.ImportAsset(path, ImportAssetOptions.ForceUpdate);
            var guid2 = AssetDatabase.AssetPathToGUID(path);
            Assert.That(guid2, Is.EqualTo(guid1));
            AssetDatabase.DeleteAsset(path);
        }

        [Test]
        public void CollabProxy_EditorDispatcher_Type_Loads()
        {
            // Corrected fixture: EditorDispatcher lives in namespace Unity.PlasticSCM.Editor.UI
            // (verified against corpus source Editor/UI/EditorDispatcher.cs:11-13 of com.unity.collab-proxy 2.14.0)
            var t = ReflectionHelper.FindType("Unity.PlasticSCM.Editor.UI.EditorDispatcher");
            Assert.That(t, Is.Not.Null, "EditorDispatcher type must load from the installed collab-proxy package");
            var flags = System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Static;
            var prop = t.GetProperty("IsOnMainThread", flags);
            if (prop != null)
            {
                var val = prop.GetValue(null);
                TestContext.Progress.WriteLine("EditorDispatcher.IsOnMainThread=" + val + " on thread " + Thread.CurrentThread.ManagedThreadId);
                Assert.That(val, Is.EqualTo(true), "EditorDispatcher must report main thread on the Editor main thread");
            }
            else
            {
                TestContext.Progress.WriteLine("IsOnMainThread property not found; type loaded OK");
            }
        }

        [Serializable]
        public class TestPayload { public string name; public int value; }

        [Test]
        public void Newtonsoft_Json_RoundTrip_Via_Installed_Assembly()
        {
            var jsonConvert = ReflectionHelper.FindType("Newtonsoft.Json.JsonConvert");
            Assert.That(jsonConvert, Is.Not.Null, "JsonConvert must load from the installed newtonsoft-json package");
            var mi = jsonConvert.GetMethod("SerializeObject", new[] { typeof(object) });
            Assert.That(mi, Is.Not.Null, "SerializeObject(object) overload must exist");
            var obj = new TestPayload { name = "probe", value = 7 };
            var json = (string)mi.Invoke(null, new object[] { obj });
            Assert.That(json, Does.Contain("probe"));
            Assert.That(json, Does.Contain("7"));
        }

        [Test]
        public void InputSystem_Assembly_Loads()
        {
            var t = ReflectionHelper.FindType("UnityEngine.InputSystem.InputSystem");
            Assert.That(t, Is.Not.Null, "InputSystem type must load from the installed inputsystem package");
        }

        [Test]
        public void VisualScripting_Assemblies_Loaded()
        {
            // Corrected fixture: visualscripting 1.9.x assemblies are named Unity.VisualScripting.*
            // (verified against corpus API index PACKAGE_PARTITIONS/com.unity.visualscripting_1.9.12.jsonl)
            var asms = AppDomain.CurrentDomain.GetAssemblies().Select(a => a.GetName().Name).ToList();
            var vsAsms = asms.Where(n => n != null && n.StartsWith("Unity.VisualScripting")).ToList();
            TestContext.Progress.WriteLine("VisualScripting assemblies: " + string.Join(",", vsAsms));
            Assert.That(vsAsms.Count, Is.GreaterThan(0), "visualscripting assemblies must be loaded in the Editor");
        }

        [Test]
        public void Pipeline_Server_Running_In_This_Editor()
        {
            var t = ReflectionHelper.FindType("Unity.Pipeline.Editor.PipelineServerStartup");
            Assert.That(t, Is.Not.Null, "PipelineServerStartup type must load");
            var serverProp = t.GetProperty("Server", System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Static);
            var server = serverProp != null ? serverProp.GetValue(null) : null;
            TestContext.Progress.WriteLine("Pipeline server instance present: " + (server != null));
            Assert.That(server, Is.Not.Null, "The Pipeline HTTP server must be running for the CLI to connect");
        }
    }
}

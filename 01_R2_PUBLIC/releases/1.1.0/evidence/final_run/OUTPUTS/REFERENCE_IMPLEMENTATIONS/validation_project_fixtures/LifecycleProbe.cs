using System.Collections.Generic;
using System.IO;
using UnityEngine;

namespace FinalImplIntel.Experiments
{
    public class LifecycleProbe : MonoBehaviour
    {
        public static readonly List<string> Events = new List<string>();
        static int frames;
        void Awake() { Events.Add("Awake f" + Time.frameCount); Debug.Log("[LifecycleProbe] Awake frame=" + Time.frameCount); }
        void OnEnable() { Events.Add("OnEnable f" + Time.frameCount); Debug.Log("[LifecycleProbe] OnEnable frame=" + Time.frameCount); }
        void Start() { Events.Add("Start f" + Time.frameCount); Debug.Log("[LifecycleProbe] Start frame=" + Time.frameCount); }
        void Update()
        {
            frames++;
            if (frames <= 3) Debug.Log("[LifecycleProbe] Update frame=" + Time.frameCount + " count=" + frames);
        }
        void OnDisable() { Events.Add("OnDisable f" + Time.frameCount); Debug.Log("[LifecycleProbe] OnDisable frame=" + Time.frameCount); }
        void OnDestroy()
        {
            Events.Add("OnDestroy f" + Time.frameCount);
            Debug.Log("[LifecycleProbe] OnDestroy frame=" + Time.frameCount);
            string path = Path.Combine(Application.dataPath, "..", "LiveExperimentLogs", "lifecycle_summary.txt");
            Directory.CreateDirectory(Path.GetDirectoryName(path));
            File.WriteAllText(path, string.Join("\n", Events));
        }
    }
}

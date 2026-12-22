using UnityEditor;
using UnityEngine;

namespace FinalImplIntel.Experiments
{
    [InitializeOnLoad]
    public static class DomainReloadProbe
    {
        static DomainReloadProbe()
        {
            int count = SessionState.GetInt("FinalImplIntel.DomainReloadCount", 0) + 1;
            SessionState.SetInt("FinalImplIntel.DomainReloadCount", count);
            Debug.Log("[DomainReloadProbe] domain load #" + count + " at " + System.DateTime.UtcNow.ToString("O"));
        }
    }
}

package dev.forge.plugin;
import java.util.List;
public record PluginResult(String pluginId, List<String> findings, double risk) {
    public PluginResult {
        if (pluginId == null || pluginId.isBlank()) throw new IllegalArgumentException("plugin id required");
        findings = List.copyOf(findings == null ? List.of() : findings);
        if (risk < 0 || risk > 1) throw new IllegalArgumentException("risk must be 0..1");
    }
}

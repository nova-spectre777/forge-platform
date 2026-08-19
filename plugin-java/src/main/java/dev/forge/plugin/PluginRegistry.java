package dev.forge.plugin;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
public final class PluginRegistry {
    private final List<ForgePlugin> plugins = new ArrayList<>();
    public void register(ForgePlugin plugin) {
        if (plugin == null) throw new IllegalArgumentException("plugin required");
        if (plugins.stream().anyMatch(p -> p.id().equals(plugin.id()))) throw new IllegalArgumentException("duplicate plugin: " + plugin.id());
        plugins.add(plugin);
    }
    public List<PluginResult> inspectAll(PluginContext context) {
        return plugins.stream().sorted(Comparator.comparing(ForgePlugin::id)).map(p -> p.inspect(context)).toList();
    }
}

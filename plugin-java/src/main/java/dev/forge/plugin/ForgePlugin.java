package dev.forge.plugin;
public interface ForgePlugin {
    String id();
    PluginResult inspect(PluginContext context);
}

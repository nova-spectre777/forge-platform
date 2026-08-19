package dev.forge.plugin;
import java.nio.file.Path;
import java.util.Map;
public final class Main {
    public static void main(String[] args) {
        Path root = Path.of(args.length == 0 ? "." : args[0]).toAbsolutePath().normalize();
        var registry = new PluginRegistry();
        registry.register(new NamingAuditPlugin());
        for (var result : registry.inspectAll(new PluginContext(root, Map.of("Java", 1)))) {
            System.out.println(result.pluginId() + " risk=" + result.risk() + " findings=" + result.findings().size());
        }
    }
}

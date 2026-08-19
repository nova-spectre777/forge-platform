package dev.forge.plugin;
import java.nio.file.Files;
import java.util.Map;
public final class PluginRegistryTest {
    public static void main(String[] args) throws Exception {
        var root = Files.createTempDirectory("forge-java-plugin");
        Files.writeString(root.resolve("Legacy_Service.java"), "class Legacy_Service {}\n");
        var registry = new PluginRegistry();
        registry.register(new NamingAuditPlugin());
        var results = registry.inspectAll(new PluginContext(root, Map.of("Java", 1)));
        assert results.size() == 1 : "expected one plugin";
        assert results.get(0).findings().size() == 1 : "expected naming finding";
        boolean duplicate = false;
        try { registry.register(new NamingAuditPlugin()); } catch (IllegalArgumentException expected) { duplicate = true; }
        assert duplicate : "duplicate plugin should fail";
        System.out.println("forge-java-plugin-tests ok");
    }
}

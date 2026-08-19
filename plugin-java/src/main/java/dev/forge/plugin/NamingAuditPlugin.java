package dev.forge.plugin;
import java.io.IOException;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.List;
public final class NamingAuditPlugin implements ForgePlugin {
    @Override public String id() { return "jvm.naming-audit"; }
    @Override public PluginResult inspect(PluginContext context) {
        List<String> findings = new ArrayList<>();
        try (var stream = Files.walk(context.repository())) {
            stream.filter(Files::isRegularFile).filter(p -> p.toString().endsWith(".java")).forEach(p -> {
                String name = p.getFileName().toString();
                if (name.contains("_")) findings.add("java file uses underscore naming: " + name);
            });
        } catch (IOException e) {
            findings.add("scan error: " + e.getMessage());
        }
        double risk = Math.min(1.0, findings.size() * 0.1);
        return new PluginResult(id(), findings, risk);
    }
}

package dev.forge.plugin;
import java.nio.file.Path;
import java.util.Map;
public record PluginContext(Path repository, Map<String, Integer> languages) {
    public PluginContext {
        if (repository == null) throw new IllegalArgumentException("repository required");
        languages = Map.copyOf(languages == null ? Map.of() : languages);
    }
}

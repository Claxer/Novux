package com.novux.core;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import com.novux.protocol.EngineResponse;

import java.lang.management.ManagementFactory;
import java.lang.management.RuntimeMXBean;
import java.lang.management.OperatingSystemMXBean;

public class EngineCommandHandler {

    public static final String ENGINE_NAME = "Novux Java Engine";
    public static final String ENGINE_VERSION = "1.0.0";

    private final ObjectMapper mapper;

    public EngineCommandHandler(ObjectMapper mapper) {
        this.mapper = mapper;
    }

    public ObjectNode handle(JsonNode request) {

        if (request == null || !request.isObject()) {

            return EngineResponse.error(
                mapper,
                request,
                "Invalid request. Expected a JSON object."
            );

        }

        String action = request.path("action").asText("").trim();

        if (action.isEmpty()) {

            return EngineResponse.error(
                mapper,
                request,
                "Missing command action."
            );

        }

        return switch (action) {

            case "ping" -> handlePing(request);

            case "health_check" -> handleHealthCheck(request);

            case "version" -> handleVersion(request);

            case "system_info" -> handleSystemInfo(request);

            default -> EngineResponse.error(
                mapper,
                request,
                "Unknown command: " + action
            );

        };

    }

    private ObjectNode handlePing(JsonNode request) {

        ObjectNode response = EngineResponse.success(
            mapper,
            request
        );

        response.put("action", "ping");
        response.put("message", "Novux Java Engine is responding.");
        response.put("engine", ENGINE_NAME);

        return response;

    }

    private ObjectNode handleHealthCheck(JsonNode request) {

        ObjectNode response = EngineResponse.success(
            mapper,
            request
        );

        response.put("action", "health_check");
        response.put("engine", ENGINE_NAME);
        response.put("version", ENGINE_VERSION);
        response.put("health", "healthy");

        response.put(
            "uptime_ms",
            ManagementFactory.getRuntimeMXBean().getUptime()
        );

        return response;

    }

    private ObjectNode handleVersion(JsonNode request) {

        ObjectNode response = EngineResponse.success(
            mapper,
            request
        );

        response.put("action", "version");
        response.put("engine", ENGINE_NAME);
        response.put("version", ENGINE_VERSION);

        response.put(
            "java_version",
            System.getProperty("java.version")
        );

        response.put(
            "operating_system",
            System.getProperty("os.name")
        );

        return response;

    }

    private ObjectNode handleSystemInfo(JsonNode request) {

        ObjectNode response = EngineResponse.success(
            mapper,
            request
        );

        Runtime runtime = Runtime.getRuntime();

        RuntimeMXBean runtimeBean =
            ManagementFactory.getRuntimeMXBean();

        OperatingSystemMXBean osBean =
            ManagementFactory.getOperatingSystemMXBean();

        long totalMemory = runtime.totalMemory();
        long freeMemory = runtime.freeMemory();
        long maxMemory = runtime.maxMemory();
        long usedMemory = totalMemory - freeMemory;

        response.put("action", "system_info");

        response.put("engine", ENGINE_NAME);
        response.put("engine_version", ENGINE_VERSION);

        // Operating system information

        response.put(
            "operating_system",
            System.getProperty("os.name")
        );

        response.put(
            "os_version",
            System.getProperty("os.version")
        );

        response.put(
            "architecture",
            System.getProperty("os.arch")
        );

        // Java runtime information

        response.put(
            "java_version",
            System.getProperty("java.version")
        );

        response.put(
            "java_runtime_version",
            System.getProperty("java.runtime.version")
        );

        response.put(
            "java_vendor",
            System.getProperty("java.vendor")
        );

        // Processor information

        response.put(
            "available_processors",
            runtime.availableProcessors()
        );

        // JVM memory information

        response.put("jvm_memory_used_bytes", usedMemory);
        response.put("jvm_memory_free_bytes", freeMemory);
        response.put("jvm_memory_total_bytes", totalMemory);
        response.put("jvm_memory_max_bytes", maxMemory);

        response.put(
            "jvm_memory_used_mb",
            usedMemory / (1024.0 * 1024.0)
        );

        response.put(
            "jvm_memory_max_mb",
            maxMemory / (1024.0 * 1024.0)
        );

        // Runtime information

        response.put(
            "uptime_ms",
            runtimeBean.getUptime()
        );

        response.put(
            "system_load_average",
            osBean.getSystemLoadAverage()
        );

        response.put("status", "success");

        return response;

    }

}

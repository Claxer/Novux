package com.novux.core;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import com.novux.protocol.EngineResponse;
import com.novux.services.SystemInformationService;

import java.lang.management.ManagementFactory;

public class EngineCommandHandler {

    public static final String ENGINE_NAME = "Novux Java Engine";
    public static final String ENGINE_VERSION = "1.0.0";

    private final ObjectMapper mapper;
    private final SystemInformationService systemInformationService;

    public EngineCommandHandler(ObjectMapper mapper) {
        this.mapper = mapper;
        this.systemInformationService =
            new SystemInformationService(mapper);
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

        response.put("action", "system_info");

        ObjectNode information =
            systemInformationService.collectInformation();

        response.setAll(information);

        return response;

    }

}

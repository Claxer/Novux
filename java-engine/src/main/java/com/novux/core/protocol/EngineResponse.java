package com.novux.protocol;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.fasterxml.jackson.databind.node.NullNode;

public final class EngineResponse {

    private EngineResponse() {
    }

    public static ObjectNode success(
            ObjectMapper mapper,
            JsonNode request
    ) {

        ObjectNode response = mapper.createObjectNode();

        copyRequestId(response, request);

        response.put("status", "success");

        return response;
    }

    public static ObjectNode error(
            ObjectMapper mapper,
            JsonNode request,
            String message
    ) {

        ObjectNode response = mapper.createObjectNode();

        copyRequestId(response, request);

        response.put("status", "error");
        response.put("message", message);

        return response;
    }

    private static void copyRequestId(
            ObjectNode response,
            JsonNode request
    ) {

        if (
            request != null
            && request.isObject()
            && request.has("request_id")
        ) {

            response.set(
                "request_id",
                request.get("request_id")
            );

        } else {

            response.set(
                "request_id",
                NullNode.getInstance()
            );

        }
    }
}

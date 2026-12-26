package com.novux;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import com.novux.core.EngineCommandHandler;
import com.novux.protocol.EngineResponse;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;

import java.nio.charset.StandardCharsets;

public class Main {

    public static void main(String[] args) {

        ObjectMapper mapper = new ObjectMapper();

        EngineCommandHandler commandHandler =
            new EngineCommandHandler(mapper);

        System.err.println(
            "Starting Novux Java Engine..."
        );

        try (
            BufferedReader reader = new BufferedReader(
                new InputStreamReader(
                    System.in,
                    StandardCharsets.UTF_8
                )
            );

            BufferedWriter writer = new BufferedWriter(
                new OutputStreamWriter(
                    System.out,
                    StandardCharsets.UTF_8
                )
            )
        ) {

            String line;

            while ((line = reader.readLine()) != null) {

                if (line.isBlank()) {
                    continue;
                }

                ObjectNode response;

                JsonNode request = null;

                try {

                    request = mapper.readTree(line);

                    response = commandHandler.handle(request);

                } catch (JsonProcessingException exception) {

                    response = EngineResponse.error(
                        mapper,
                        null,
                        "Invalid JSON request."
                    );

                } catch (Exception exception) {

                    System.err.println(
                        "Engine command failed: "
                        + exception.getMessage()
                    );

                    response = EngineResponse.error(
                        mapper,
                        request,
                        "Internal engine error."
                    );

                }

                writer.write(
                    mapper.writeValueAsString(response)
                );

                writer.newLine();
                writer.flush();

            }

        } catch (Exception exception) {

            System.err.println(
                "Novux Java Engine stopped: "
                + exception.getMessage()
            );

        }

        System.err.println(
            "Novux Java Engine has stopped."
        );

    }

}

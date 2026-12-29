package com.novux.services;

import java.lang.management.ManagementFactory;
import java.lang.management.RuntimeMXBean;
import java.lang.management.OperatingSystemMXBean;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class SystemInformationService {

    private static final String ENGINE_NAME = "Novux Java Engine";
    private static final String ENGINE_VERSION = "1.0.0";

    private final ObjectMapper mapper;

    public SystemInformationService(ObjectMapper mapper) {
        this.mapper = mapper;
    }

    public ObjectNode collectInformation() {

        ObjectNode information = mapper.createObjectNode();

        Runtime runtime = Runtime.getRuntime();

        RuntimeMXBean runtimeBean =
            ManagementFactory.getRuntimeMXBean();

        OperatingSystemMXBean osBean =
            ManagementFactory.getOperatingSystemMXBean();

        long totalMemory = runtime.totalMemory();
        long freeMemory = runtime.freeMemory();
        long maxMemory = runtime.maxMemory();
        long usedMemory = totalMemory - freeMemory;

        // Engine information

        information.put("engine", ENGINE_NAME);
        information.put("engine_version", ENGINE_VERSION);

        // Operating system information

        information.put(
            "operating_system",
            System.getProperty("os.name", "Unknown")
        );

        information.put(
            "os_version",
            System.getProperty("os.version", "Unknown")
        );

        information.put(
            "architecture",
            System.getProperty("os.arch", "Unknown")
        );

        information.put(
            "available_processors",
            runtime.availableProcessors()
        );

        // Java runtime information

        information.put(
            "java_version",
            System.getProperty("java.version", "Unknown")
        );

        information.put(
            "java_runtime_version",
            System.getProperty("java.runtime.version", "Unknown")
        );

        information.put(
            "java_vendor",
            System.getProperty("java.vendor", "Unknown")
        );

        information.put(
            "java_vm_name",
            System.getProperty("java.vm.name", "Unknown")
        );

        information.put(
            "java_vm_version",
            System.getProperty("java.vm.version", "Unknown")
        );

        information.put(
            "java_vm_vendor",
            System.getProperty("java.vm.vendor", "Unknown")
        );

        // JVM memory information

        information.put("jvm_memory_used_bytes", usedMemory);
        information.put("jvm_memory_free_bytes", freeMemory);
        information.put("jvm_memory_total_bytes", totalMemory);
        information.put("jvm_memory_max_bytes", maxMemory);

        information.put(
            "jvm_memory_used_mb",
            usedMemory / (1024.0 * 1024.0)
        );

        information.put(
            "jvm_memory_free_mb",
            freeMemory / (1024.0 * 1024.0)
        );

        information.put(
            "jvm_memory_total_mb",
            totalMemory / (1024.0 * 1024.0)
        );

        information.put(
            "jvm_memory_max_mb",
            maxMemory / (1024.0 * 1024.0)
        );

        // Runtime information

        information.put(
            "uptime_ms",
            runtimeBean.getUptime()
        );

        information.put(
            "system_load_average",
            osBean.getSystemLoadAverage()
        );

        // JVM configuration

        information.put(
            "java_home",
            System.getProperty("java.home", "Unknown")
        );

        information.put(
            "default_timezone",
            System.getProperty("user.timezone", "Unknown")
        );

        information.put(
            "file_encoding",
            System.getProperty("file.encoding", "Unknown")
        );

        information.put(
            "available_memory_processors",
            runtime.availableProcessors()
        );

        information.put("status", "success");

        return information;
    }
}

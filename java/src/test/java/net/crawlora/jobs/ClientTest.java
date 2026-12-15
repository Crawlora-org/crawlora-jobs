package net.crawlora.jobs;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class ClientTest {
    private HttpServer server;
    private volatile int status = 200;
    private volatile String contentType = "application/json";
    private volatile String body = "{\"ok\":true}";
    private volatile long delayMillis;
    private final AtomicReference<String> seenKey = new AtomicReference<>();
    private final AtomicReference<String> seenUri = new AtomicReference<>();
    private String baseUrl;

    @BeforeEach void startServer() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            seenKey.set(exchange.getRequestHeaders().getFirst("x-api-key"));
            seenUri.set(exchange.getRequestURI().toASCIIString());
            try { if (delayMillis > 0) Thread.sleep(delayMillis); }
            catch (InterruptedException error) { Thread.currentThread().interrupt(); }
            byte[] bytes = body.getBytes(java.nio.charset.StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", contentType);
            exchange.sendResponseHeaders(status, bytes.length);
            try (var output = exchange.getResponseBody()) { output.write(bytes); }
        });
        server.start();
        baseUrl = "http://127.0.0.1:" + server.getAddress().getPort() + "/api/v1";
    }

    @AfterEach void stopServer() { if (server != null) server.stop(0); }

    @Test void platformCatalogIsAnExactAllowlistAndExposesDirectMethod() throws Exception {
        assertEquals(168, Client.OPERATION_IDS.size());
        assertEquals(List.of("amazon-jobs-categories", "amazon-jobs-job", "amazon-jobs-search", "apple-jobs-job", "apple-jobs-locations", "apple-jobs-search", "arbeidsplassen-ad", "arbeidsplassen-filters", "arbeidsplassen-locations", "arbeidsplassen-search", "arbeitsagentur-employer", "arbeitsagentur-filters", "arbeitsagentur-internships", "arbeitsagentur-job", "arbeitsagentur-jobs", "arbeitsagentur-occupations", "arbeitsagentur-places", "arbeitsagentur-suggest", "buscadordeempleo-filters", "buscadordeempleo-search", "buscadordeempleo-vacancy", "dpsa-circular", "dpsa-circulars", "dpsa-post", "dpsa-posts", "eures-filters", "eures-job", "eures-locations", "eures-occupations", "eures-search", "eures-skills", "eures-stats", "findajob-filters", "findajob-job", "findajob-locations", "findajob-search", "google-jobs-job", "google-jobs-search", "hellowork-codes", "hellowork-filters", "hellowork-job", "hellowork-search", "hkies-filters", "hkies-job", "hkies-job-titles", "hkies-search", "ibm-jobs-filters", "ibm-jobs-job", "ibm-jobs-search", "indeed-countries", "indeed-job", "indeed-locations-suggest", "indeed-search", "iskur-districts", "iskur-filters", "iskur-job", "iskur-occupations", "iskur-search", "jobbank-job", "jobbank-job-how-to-apply", "jobbank-job-titles-suggest", "jobbank-locations-suggest", "jobbank-search", "jobbank-search-facets", "jobroom-job", "jobroom-localities-suggest", "jobroom-occupation-labels", "jobroom-occupations-suggest", "jobroom-search", "jobroom-search-filters", "jobs-ashby-board", "jobs-company-search", "jobs-eightfold-board", "jobs-eightfold-job", "jobs-gem-board", "jobs-greenhouse-board", "jobs-greenhouse-job", "jobs-gupy-board", "jobs-gupy-job", "jobs-hiring-signals", "jobs-icims-board", "jobs-icims-job", "jobs-lever-posting", "jobs-lever-postings", "jobs-oracle-board", "jobs-oracle-job", "jobs-personio-feed", "jobs-phenom-board", "jobs-phenom-job", "jobs-pinpoint-board", "jobs-recruitee-offer", "jobs-recruitee-offers", "jobs-rippling-board", "jobs-rippling-job", "jobs-smartrecruiters-posting", "jobs-smartrecruiters-postings", "jobs-teamtailor-jobs", "jobs-ukg-board", "jobs-workable-posting", "jobs-workable-postings", "jobs-workday-board", "jobs-workday-job", "jobtech-ad", "jobtech-complete", "jobtech-search", "jobtech-taxonomy-autocomplete", "jobtech-taxonomy-concepts", "jobtech-taxonomy-types", "jobtech-taxonomy-versions", "karirhub-codes", "karirhub-search", "karirhub-skills", "karirhub-vacancy", "meta-jobs-job", "meta-jobs-list", "meta-jobs-search", "mpsv-codelists", "mpsv-districts", "mpsv-job", "mpsv-municipalities", "mpsv-regions", "mpsv-search", "mycareersfuture-companies-search", "mycareersfuture-company", "mycareersfuture-company-jobs", "mycareersfuture-job", "mycareersfuture-job-titles-suggest", "mycareersfuture-search", "mycareersfuture-search-filters", "mycareersfuture-skills-suggest", "mymsd-filters", "mymsd-job", "mymsd-locations", "mymsd-search", "ncs-filters", "ncs-functional-areas", "ncs-international", "ncs-job", "ncs-search", "ncs-suggest", "neaims-filters", "neaims-job", "neaims-search", "neaims-similar", "taiwanjobs-codes", "taiwanjobs-filters", "taiwanjobs-job", "taiwanjobs-search", "tesla-jobs-job", "tesla-jobs-list", "tyomarkkinatori-codes", "tyomarkkinatori-job", "tyomarkkinatori-occupations", "tyomarkkinatori-search", "usajobs-filters", "usajobs-job", "usajobs-search", "usajobs-suggest", "work24-codes", "work24-filters", "work24-job", "work24-search", "workforceaustralia-filters", "workforceaustralia-in-demand", "workforceaustralia-job", "workforceaustralia-occupations", "workforceaustralia-search", "workforceaustralia-suggest"), Client.OPERATION_IDS);
        assertEquals(new java.util.TreeSet<>(Client.OPERATION_IDS), new java.util.TreeSet<>(Client.operations().keySet()));
        assertEquals(Client.OPERATION_IDS.size(), new Client("key").getOperationCount());
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertThrows(IllegalArgumentException.class, () -> client.request("instagram-search", Map.of()));
            Object result = client.request("amazon-jobs-job", Map.ofEntries(Map.entry("id", "value &/one")));
            assertInstanceOf(Map.class, result);
            assertEquals("test-key", seenKey.get());
            assertTrue(seenUri.get().startsWith("/api/v1/"));
            assertTrue(seenUri.get().contains("%26"), "query values should be URL encoded");
            // This operation has no path parameters to encode.
        }
    }

    @Test void directMethodUsesTheSameOperationDispatch() throws Exception {
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            Object result = Client.class.getMethod("amazonJobsJob", Map.class).invoke(client, Map.ofEntries(Map.entry("id", "value &/one")));
            assertInstanceOf(Map.class, result);
        }
    }

    @Test void returnsPlainTextWhenTheHostedResponseIsText() {
        contentType = "text/plain; charset=utf-8";
        body = "line one\nline two";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertEquals("line one\nline two", client.request("amazon-jobs-categories", Map.of()));
        }
    }

    @Test void surfacesHttpErrorsAndTimeouts() {
        status = 422;
        body = "{\"code\":422,\"msg\":\"bad input\"}";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            CrawloraException error = assertThrows(CrawloraException.class,
                    () -> client.request("amazon-jobs-job", Map.ofEntries(Map.entry("id", "value &/one"))));
            assertEquals(422, error.statusCode());
            assertTrue(error.getMessage().contains("bad input"));
        }
        status = 200;
        delayMillis = 250;
        try (Client client = new Client("test-key", baseUrl, Duration.ofMillis(20))) {
            assertThrows(CrawloraException.class, () -> client.request("amazon-jobs-job", Map.ofEntries(Map.entry("id", "value &/one"))));
        }
    }

    @Test void rejectsInvalidEnumsAndClosedClientCalls() {
        assertThrows(IllegalArgumentException.class, () -> new Client("key", baseUrl, Duration.ofSeconds(1)).request("amazon-jobs-search", Map.ofEntries(Map.entry("category", "__invalid_java_test_enum__"))));
        Client client = new Client("key", baseUrl, Duration.ofSeconds(1));
        client.close();
        assertThrows(IllegalStateException.class, () -> client.request("amazon-jobs-job", Map.ofEntries(Map.entry("id", "value &/one"))));
    }
}

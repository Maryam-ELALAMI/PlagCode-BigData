# Build the upstream community releases from source, without a withdrawn Docker Hub image.
FROM golang:1.25-bookworm AS server-build
RUN CGO_ENABLED=0 go install github.com/minio/minio@RELEASE.2025-10-15T17-29-55Z

FROM golang:1.25-bookworm AS client-build
RUN CGO_ENABLED=0 go install github.com/minio/mc@RELEASE.2025-08-13T08-35-41Z

FROM debian:bookworm-slim AS server
COPY --from=server-build /go/bin/minio /usr/local/bin/minio
COPY --from=server-build /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
ENTRYPOINT ["/usr/local/bin/minio"]

FROM debian:bookworm-slim AS client
COPY --from=client-build /go/bin/mc /usr/local/bin/mc
COPY --from=client-build /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
ENTRYPOINT ["/usr/local/bin/mc"]

# Giai đoạn build
# ==========================================
# STAGE 1: BUILD
# ==========================================
# TODO D1: Chọn image Gradle + JDK 21, đặt tên stage build.

FROM gradle:8.14-jdk21 AS build

USER root
WORKDIR /build

# TODO D2: Sao chép file Gradle và tải dependency trước khi sao chép mã nguồn.

COPY build.gradle settings.gradle ./
RUN gradle --no-daemon dependencies

COPY src ./src

# TODO D3: Build file app.jar.

RUN gradle --no-daemon bootJar -x test

# Giai đoạn runtime
# TODO D4: Chọn image chỉ chứa JRE 21.

FROM eclipse-temurin:21-jre-alpine

WORKDIR /app

RUN addgroup -S app && adduser -S -G app app

# TODO D5: Lấy duy nhất file JAR từ stage build và chạy non-root.

COPY --from=build /build/build/libs/app.jar /app/app.jar

RUN chown app:app /app/app.jar

USER app

# TODO D6: EXPOSE và ENTRYPOINT dạng exec.

EXPOSE 8080

ENTRYPOINT ["java", "-jar", "/app/app.jar"]

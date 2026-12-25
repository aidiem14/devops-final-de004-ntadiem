# Giai đoạn build
# TODO D1: Chọn image Gradle + JDK 21, đặt tên stage build.
______
USER root
WORKDIR /build

# TODO D2: Sao chép file Gradle và tải dependency trước khi sao chép mã nguồn.
# ______
# ______
COPY src ./src

# TODO D3: Build file app.jar.
# ______

# Giai đoạn runtime
# TODO D4: Chọn image chỉ chứa JRE 21.
# ______
WORKDIR /app
RUN addgroup -S app && adduser -S -G app app

# TODO D5: Lấy duy nhất file JAR từ stage build và chạy non-root.
# ______
# ______
# ______

# TODO D6: EXPOSE và ENTRYPOINT dạng exec.
# ______
# ______

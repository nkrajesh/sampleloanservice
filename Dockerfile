FROM amazoncorretto:21
WORKDIR /app
# Add Maintainer Info
LABEL maintainer="nkrajesh@hotmail.com"
# Set the application port (optional, but good for explicit documentation)
ENV APP_PORT=8080
EXPOSE ${APP_PORT}

# Add the application's jar to the container
COPY target/*.jar /app/app.jar

# Run the jar file
# ENTRYPOINT ["java","-jar","-Dserver.port=${APP_PORT}","/app.jar"]
ENTRYPOINT ["java","-jar","-Dserver.port=${APP_PORT}","/app/app.jar"]
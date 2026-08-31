# Flask MySQL Docker Application

A simple Flask web application connected to a MySQL database and containerized using Docker Compose.

## Prerequisites

### Windows

Install the following:

* [Docker Desktop](https://www.docker.com/products/docker-desktop/)
* Enable the **WSL 2 backend** during Docker Desktop setup if prompted.

> WSL 2 is not required as a separate installation if Docker Desktop is already configured with the WSL 2 backend.

### Linux

Install:

* Docker Engine
* Docker Compose

## 1. Clone the Repository

```bash
git clone https://github.com/AbdelAziz07-10/Docker_Task.git
cd Docker_Task
```

## 2. Configure Environment Variables

The project uses environment variables for the MySQL and Flask configuration.

Create the local `.env` file from the provided example:

```bash
cp .env.example .env
```

Open the `.env` file and provide the required values.

## 3. Build and Start the Containers

Run:

```bash
docker compose up --build
```

Docker Compose will:

* Build the Flask application image.
* Build the MySQL database image.
* Create the required Docker network.
* Start the MySQL container.
* Start the Flask application container.
* Initialize the MySQL database using the provided SQL initialization script.
* Create a persistent Docker volume for MySQL data.

## 4. Access the Application

Once the containers are running, open:

```text
http://localhost:8000
```

The application is exposed using the following port mapping:

```text
Host:8000 → Flask Container:5000
```

## 5. Check Running Containers

To verify that both services are running:

```bash
docker compose ps
```

You should see the following services:

```text
mysql
flask-app
```

## 6. View Application Logs

To view the logs of all services:

```bash
docker compose logs
```

To view only the Flask application logs:

```bash
docker compose logs flask-app
```

To view only the MySQL logs:

```bash
docker compose logs mysql
```

## 7. Stop the Application

To stop the containers:

```bash
docker compose down
```

This stops and removes the containers while keeping the MySQL data stored in the Docker volume.

## 8. Stop the Application and Remove Database Data

If a completely fresh database is required:

```bash
docker compose down -v
```

> This removes the Docker volume containing the MySQL data. The database will be initialized again the next time the application is started.
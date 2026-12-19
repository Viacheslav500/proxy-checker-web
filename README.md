# proxy-checker-web
It's a simple web app for checking **free** proxies. 

## About the project

This project is a simple web site. It has basic HTML and CSS and it uses Python for the main logic of checking, Flask for the web app (Gunicorn is also installed and it runs in Docker before Flask), MySQL for the database, uv for Python package management. 

The project uses the requests library to check a proxy. It sends a GET-request to the Instagram site (it can be changed in the main_checker file if necessary) and if the answer is 200, the proxy is considered to be valid. If there is another answer, not 200, or some error it will be counted as invalid. 

The web part consists of Flask, MySQL, HTML, CSS. There are simple routes for the main page, a page with checker itself, a page with history of all the results (date and time, proxy or whatever the user entered and the result for that). Also there is a simple sign-up form - only nickname and password are required.

## How to install

Note that everything was checked solely on local machines. No real VPS was used for this project. 

First of all, install Docker and Docker Compose on the machine. Check that it's available and ready to use. Then clone the project on the machine. 

The whole project is already in the Docker Compose file with necessary dependencies and commands to start. 

Go to the main directory of the project (it's where Dockerfile and docker-compose.yml are located) and create an **.env** file. There is an example of such file in the project named **env_example**. Add your own passwords and secret keys to your own **.env**. 

From the same main directory start the Docker compose with the command: 

```bash
docker compose up -d --build 
```

It will start two containers: one with Flask app which is running on Gunicorn, the other one is MySQL for database. The app container will be ready only after the database is. 

After that everything is done. 

On a local machine it works through the browser at the address **http://127.0.0.1:5000/** 

If it doesn't work, check the logs of the containers by the command:

```bash
docker compose logs --tail=100 
```

This command will show the last 100 (it can be changed, depending on how many rows of logs are needed) of logs. 

There can be some problems with the port, so make sure that port 5000 is free for Docker Compose. 

## Initial idea

The main purpose of the project was to understand how to make a simple web site with a few routes. Originally it had to be fully private and didn't collect any information from users except proxy data. And it was supposed to be a single-page web site. 

But at some point it was interesting to see how web sites are tracking users by their IP address, so a function that gets that data and collects it in the database was added. Also some changes were made in the database.sql file - one more table was added. 

After that it was decided to add a simple registration form - also because it was interesting to understand how to do it. Forms with HTML were done, later it was necessary to learn about sessions in Flask which help to keep the user in a required state on the site. But originally it wasn't planned, so it's the simplest registration; it doesn't give any special things or functions to the user. Just a useless form if it comes from a business point of view. 

As a result, the database schema is not perfect at all, its logic is extremely bad because everything (the idea, plans and so on) was changing. The more was learnt the more was needed to add in the project.

Now it has a database which works as it should, simple way to check a **free proxy**, simple history and registration is not required for checking. Of course, it can be made as a necessary thing - registration - but personally don't like the websites which don't let you do a single thing and already demand users' data. 

As a good thing it has a limiter on the proxy checker (there is a certain number of available attempts to check a proxy per minute), that applies to registration and sign-in as well. 

## What can be added to make it better?

Of course this project is far from a good one though it's not the worst. 

There is always room to make everything better. And it applies to the proxy checker as well. 

1. First of all, there is a limiter but right now everything for it is stored in 'memory://' which is not really good for a real service. Redis should be installed and it's better to put Redis as a service in Docker Compose too. 

2. Dockerfile runs as the root user. A non-root user should be created as it gives less access to the container. 

3. Migrations for the database. It's a huge topic to learn and it will be great to add to this project. But everything regarding working with the database (meaning queries to DB) in this project is written manually, so migrations and a script for them will be done in the same way. 

4. Add cookies. Right now there are no cookies.  

5. Make the script for checking a proxy better. For now it sends a request to Instagram and that's all. Perhaps there are some more things to see and make it better than now. 

6. Add more tests. To be honest, tests were rather difficult to come up with because hadn't learn how to create mock request and so on. Right now the tests cover basic work of the web site but some issues are still not covered by tests. 

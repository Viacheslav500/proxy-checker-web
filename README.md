# proxy-checker-web
It's a simple web app for checking **free** proxies. 

## About the project

This poject is a simple web site. It has basic HTML and CSS, it uses Python for the main logic of checking, Flask for web app (Gunicorn is also install and it run in Docker before Flask), MYSQL for database, uv for Python package management. 

The project uses requests library to check a proxy. It sends a GET-request to instagram site (it can be changed in the main_checker file if it feels necessary) and if the answer is 200 the proxy is considered to be valid. If there is another answer, not 200, or some error it will be counted as the invalid one. 

The web part consists of Flask, MYSQL, HTML, CSS. There are simple routes for the main page, page with checker itselt, page with history of all the results (data  and time, proxy or whatever user entered and the result for that). Also there is a simple sign-in form - only nickname and password are requiered.

## How to install

Note that everything was checked solely on local machines. No real VPS was used for this project. 

First of all, install Docker and Docker Compose on the machine. Check that it's available and ready to use. Then clone the project on the machine. 

All the project is already in docker compose file with necesary dependencies and commands to start. 


From the main directory of the project (it's where Dockerfile and docker-compose.yml are located) and create **.env** file. There is an example of such file in the project. Add your own passwords and secret keys in your own **.env**. 

From the same main directory start the Docker compose with the command: 

``` docker compose up -d --build ```

It will start two containers: one with flask app which is running on Gunicorn, the other one is MYSQL for database. The app container will be ready only after database is. 

After that everything is done. 

On local machine it works through the browser on address **http://127.0.0.1:5000/** 

If it doesn't work, check the logs of the containers by the command:

``` docker compose logs --tail=100 ```

This command will show the last 100 (it can be changed, depends on how many rows of logs are needed) of logs. 

There can be some problems with port, so make sure that port 5000 are free for the docker compose. 

## Initial idea

The main purpose of the project was to understand how to make a simple web site with a few routes. Originally it was fully private and didn't collect any information from users except proxy data. And it had be a single-page web site. 

But at some point it was interesting to see how web sites are tracking users by their ip address, so for the function which get that data and collect it in database was made. Also some changes were made in database.sql file - one more table was added. 

After that it was decided to add a simple registration form - also because it was interesting to understand how to do it. Forms whi HTML were done, later it required to learn about sessions in Flask which help to keep the user in a necessary state on the site. But originally it wasn't in plans, so it's the simpliest registration, it doesn't give any special things or functions to the user. Just a useless form if it comes from business point of view. 

As a result, the database scheme is not perfect at all, its logic extremely bad because everything (the idea, plans and so on) was changing. The more was learnt the more was needed to add in the project.

Now it has a database which works as it should be, simple way to check a **free proxy**, simple history and not required for checking registration. Of course, it can be made as a necessary thing - registration - but personally don't like the web sites which doesn't let you do a single thing and already screaming for users' data. 

As a good thing it has a limiter on proxy checker (there is a certain number of available attempts to check proxy per minute), that goes for registration and sign-in as well. 

## What can be added to make it better?

Of course this project is far from a good one though it's not the worst. 

There is always a room to make evverything better. And it goes for proxy checker as well. 

1. First of all, there is a limiter but right now everything for that is stored in 'memory://' which is not really good for a real service. There should be installed Redis and it's better to put Redis as a service in docker compose too. 

2. Dockerfile works from root user. Non-root user should be created as it gives less access to the container. 

3. Migrations for database. It's a huge topic to learn and it will be great to add to this project. But everything regarding with work with database (meant requests to DB) in this project is written manually, so migrations and a script for them will be done in the same way. 

4. Add cookies. 

5. Make the script for checking a proxy better. For now it sends request to instagram and that's all. Perhaps there are some more things to see and make it better than now. 

6. Add more tests. To be honest, tests were rather difficult to made up because hadn't learn how to make mock-request and so on. Right now the tests covers basic work of the web site but some issues are still not covered with tests. 

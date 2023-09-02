*This page is a work in progress, and is continuously changing!*

If this doesn't work, please join our Discord at https://discord.gg/9JQEYjkSNk and we'll help you out!

## Prerequisites
To begin, please clone or download this repository.

**Note:** *The below steps plan to be migrated to an easier, in editor solution in the future.*

If you prefer to install these tools yourself, the listed requirements are below. Otherwise, the below requirements can be completed by ``LinuxSetup.sh`` or ``WindowsSetup.bat`` depending on your platform.

To do so, please launch your corresponding Setup script, and run the options that will satisfy the below listed requirements:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/61c00d5c-83da-4bf5-b32e-105933ebea88)

You will not have a console output in some cases if it is already detected and installed.

- Install Docker. *If you're on Windows, please install WSL 2 first*
- Install the DotNet 7 SDK. *If you're on Windows, doing this via Visual Studio is recommended*
- Install the DotNet-EF (Entity Framework) addon. *If you're on Windows, doing this via Visual Studio is recommended*

After the above is complete, please ensure you have Unity ``2022.1.23f`` installed. Other versions can be used, but there are no guarantees it will work as expected. This will be updated over time.

## Initial Setup
Open the ``FishMO-Utils`` solution located in the ``FishMMO-Utils`` directory, and build the ``FishMMO-Utils`` project in **RELEASE** mode. This will copy all of the necessary **C# libraries** to your **FishMMO/Assets/Plugins** folder.

Open the ``FishMO-DB`` solution located in the ``FishMMO-DB`` directory, and build the ``FishMMO-DB`` project in **RELEASE** mode. This will copy all of the necessary **Database libraries** to your **FishMMO/Assets/Plugins** folder.


This will copy a file named ``FishMMO-DB.dll`` into your ``FishMMO/Assets/Plugins/Database`` directory. This is used by all of the servers in order to connect to, and do operations with, your database.

## Database Setup
If you would like to use our utility tools again, as listed previously, open ``LinuxSetup.sh`` or ``WindowsSetup.bat`` based on your OS.

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/0939e27e-35e1-4822-9128-088205fd20f9)

You will need to:
1. Create a container (this will be used for your PostgreSQL database)
2. Create an initial migration (this will be used to get the database compatible with the project, you can create a new migration if you need to update the database in the future)

If you do not wish to use this setup method, please install and run a PostgreSQL v14 database, build an entity framework migration, and execute this on your database.

## Database configuration
If you did a custom installation, or have secured your database, you will need to update the ``Database.cfg``, located in the root directory of the project. Open it in a text editing program, and you will see something like the below:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/e318bede-e1df-4536-a4b2-7275b407e461)

Please modify these values according to the changes needed.
- DbName: The name of the database in PostgreSQL
- DbUsername: The username needed to login to the database
- DbPassword: The password needed to login to the database
- DbAddress: The IP of the database (in development, this is likely localhost / 127.0.0.1)
- DbPort: The port your database is accessible on

This configuration is copied to the root directory of your server builds, and is used from the root directory while in editor. Please do not store your production configuration in your version control, and simply replace the ``Database.cfg`` file in your server builds when deploying them.

## Running the project
If you are running on your local machine, the default ``LoginServer.cfg``, ``WorldServer.cfg``, and ``SceneServer.cfg`` configurations should be usable. If not, please go to the next section ``Login, World, and Scene Server configuration`` before continuing.

1. Open the ``FishMMO`` directory in Unity, you can add this folder to your ``Unity Hub`` for quick and easy access.
2. Open the ``FishMMO`` toolbar as pictured below, and click both ``(Your OS) 64 Server Build`` and ``(Your OS) 64 Client Build``, you can build 32 bit versions of these, however it is recommended against.

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/2ea1c4ce-2440-43a8-a788-38eefce2f8b6)

When you do this, you'll be prompted for a directory, we recommend making a folder called ``Builds`` next to your ``Asset`` folder, and making a folder for both ``Client`` and ``Server`` within. This would look like the below:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/0f047f87-ebab-4502-bfb6-3f5e2b763c29)

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/6e0cf901-6901-4230-9303-1e842276f06f)

3. Launch ``FishMMOClient.exe`` (in your client build location), and ``START.bat`` (in your server build location)

Congratulations! You're now up and running!

If you would like to debug ``Client``, ``Login Server``, ``World Server``, or ``Scene Server`` in editor, instead of having to build it every time you make a change:

Open the ``Scenes`` folder in your project, in here you'll find ``Bootstraps``, open this.
You will find 5 scenes:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/39654d31-2cfb-4f9d-9b4a-f03767eea3ea)

- ClientBootstrap: You can open and run it in editor to start the client, this is the default entry for client builds
- LoginServer: You can open and run it in editor to start the login server
- SceneServer: You can open and run it in editor to start the scene server
- ServerLauncher: Do not run this in editor, it is the default entry point for server builds, and is configured to run Login, World, or a Scene server based on launch parameters, an example of this is in the previously mentioned ``START.bat``
- WorldServer: You can open and run it in editor to start the world server

## Login, World, and Scene Server configuration
Configuring these 3 can be done by editing the ``LoginServer.cfg``, ``WorldServer.cfg``, or ``SceneServer.cfg``.

Login Server:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/c01db946-5db7-4045-a929-c2984c4a6f17)

Login does not use the ``RelayAddress`` or ``RelayPort`` options, please leave these as is.
- ServerName: The display name in the console while running
- MaximumClients: The max clients allowed to connect to an instance of this server
- Address: The binded address of this server
- Port: The binded port of this server, this cannot conflict with other servers on the same machine (and must be exposed to the internet in production)

World Server:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/d72ec972-b6cc-479f-8031-751d00ccb31d)

The world server's config is the exact same as the login server, as it does not use the ``RelayAddress`` or ``RelayPort`` options. The only difference here is it's display name, and it runs on a different port.

Scene Server:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/e72aa305-070f-4303-8c86-d00d088708cb)

This is different than the last two configs.
- RelayAddress: This is the address of the world server this scene server is connected to
- RelayPort: This is the port of the world server this scene server is connected to

Beyond these differences, it also, like the world server, runs on a different port and has it's own display name.

These are all used in editor in their original location (at the root of the project), and will be copied into server builds. In production with many of these servers, you will want to configure each server individually to prevent things such as port conflicts, naming servers based on their server (or other identifying value) to help finding out which server is which, and connecting scene servers to their corresponding world servers.

## Upgrade Guide
Currently there is no good way to upgrade your project. We'll be working on this as time goes on.

As of current, please close your project, delete FishMMO's files, and then copy the new version into your project.

(Maybe we'll move to a Unity package or some other method to make this easier in the future - Djgaven588)

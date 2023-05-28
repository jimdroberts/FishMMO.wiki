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

## Initial Setup
Open the ``FishMO-DB`` solution located in the ``FishMMO-DB`` directory, and build the ``FishMMO-DB`` project in **Release** mode.

This will copy a file named ``FishMMO-DB.dll`` into your ``FishMMO/Assets/Plugins/Database`` directory. This is used by all of the servers in order to connect to, and do operations with, your database.

## Database Setup
If you would like to use our utility tools again, as listed previously, open ``LinuxSetup.sh`` or ``WindowsSetup.bat`` based on your OS.


## Database configuration

## Login, World, Scene server configuration


## Upgrade Guide
Currently there is no good way to upgrade your project. We'll be working on this as time goes on.

As of current, please close your project, delete FishMMO's files, and then copy the new version into your project.

(Maybe we'll move to a Unity package or some other method to make this easier in the future - Djgaven588)

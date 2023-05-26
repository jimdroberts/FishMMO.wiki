# Teleporters
Teleporters are how you move players between various scenes! These are handled by the Scene Server, and it is completely authoritive over this.

## Setup
To setup a teleporter, add the ``Teleporter`` script to a GameObject. In addition, add a collider with ``Trigger`` set to true, with a tag on the object of ``Teleporter`` (or your configured teleporter tag). It should look like below:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/a31ea910-8e4c-4733-9603-7d747bac6d03)

The trigger collider will act as the area where if a player enters it, they will be teleported.

Once you have done this, add an empty child GameObject parented to the GameObject you just created. This will be the position you spawn at once going back through another teleporter, this will need the ``TeleporterDestination`` tag (or your configured teleporter destination tag).

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/d4ef72e4-c8ff-4206-89a5-d91c6ee7c007)

The naming of these objects is important. Your main teleporter object is the name of your teleporter, this should be unique. The child object of your teleporter's name should be ``From`` followed by the name of the teleporter you wish to link.

Here is a pair of teleporters as an example:

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/d7e1fc59-955b-4ba1-9cc5-e626efbcd2cf)

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/b87acfcc-a78f-461b-90f1-0b357e40cd28)


## Baking
Teleporters need to be backed into your ``WorldSceneDetails`` in order to apply. Open your ``WorldSceneDetails`` Scriptable Object, and click the Rebuild button.

After the baking is complete, you should see that under "Scene Name" > Teleporters > "Your Teleporter Object's Name", the parameters for your teleporter are now visible.

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/793f4de8-eab1-441a-8274-15c3b2b08e25)

## Loading Screens
You can specify sprites for your teleporters so that the loading screen is talored to the region you are teleporting to. You can do this by going to your ``WorldSceneDetails``, find your teleporter, and change the ``SceneTransitionImage`` to the sprite of your choosing.

![image](https://github.com/jimdroberts/FishMMO/assets/26828397/e1e398e5-8492-471f-be9a-2a6168692271)

This sprite is preserved between bakes of the ``WorldSceneDetails``, so long as the teleporter name remains the same.
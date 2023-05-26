# World Boundaries
World boundaries are used to keep players within your expected play area!

World boundaries are always inclusive, so if a player is outside of these boundaries, they will be respawned.

## Types of boundaries
At present, there are two types of boundaries. SceneBoundary, and TerrainBoundary.
- Scene Boundary: An AABB (Axis Aligned Bounding Box) you can put onto any GameObject.
- Terrain Boundary: A more specific Scene Boundary used specifically for terrain. This will automatically fit the terrain it has been placed on, and can be edited to be offset on the X, Y, and Z axis. X and Z will be equal on both sides of your terrain, while Y will offset the top boundary.

## Using Boundaries

### Terrain Boundary
Terrain boundaries are the simplest. After putting the ``TerrainBoundary`` script onto a GameObject with terrain, it will look like the below:

![image](https://github.com/djgaven588/FishMMO/assets/26828397/53a939fb-e20d-4034-beed-365ea7bd555a)
- Boundary Offset: Will offset the size of your boundary. On the X, and Z axis, this will expand or shrink equally on both sides based on the center of the terrain. The Y axis will always lock to the bottom of terrain, and the offset will only change the upper bound.
- Terrain Size: A readonly properly to tell you how large the terrain is. This is updated when the terrain is selected.
- Terrain Offset: A readonly properly to tell you the offset from the origin of the terrain, to it's center point.

### Scene Boundary
Scene boundaries are more generic than Terrain Boundaries, they give you full control over the positioning and sizing of the boundary.
After putting the ``SceneBoundary`` script onto any GameObject (empties with their own descriptive name are recommended), it will look like the below:

![image](https://github.com/djgaven588/FishMMO/assets/26828397/b6b26713-c1dd-4367-bced-288198bf6108)
- Boundary Size: Similar to the behavior of Unity's Box collider, this size is centered around the origin of the object. This is not the extends, and is the full measurement of size.
- Origin: This is determined by the object's position.

### Baking Boundaries
Boundaries need to be backed into your ``WorldSceneDetails`` in order to apply. Open your ``WorldSceneDetails`` Scriptable Object, and click the ``Rebuild`` button.

After the baking is complete, you should see that under "Scene Name" > Boundaries > "Your Boundary Object's Name", the parameters for your boundary are now visible.

![image](https://github.com/djgaven588/FishMMO/assets/26828397/16ae432b-51b1-45cd-b9ce-e3139d353f87)

These will apply during gameplay, and are handled by the Scene Server to be enforced. By default this will be checked every few seconds to reduce CPU usage.

## Changing Boundary Check Rate
Under your ``Character System`` (this is part of the ``ServerSystems`` prefab for the scene server by default), you can change the ``Out Of Bounds Check Rate`` to be your desired rate (in seconds between checks). This is recommended to be every few seconds for performance, but can be done as quickly as every frame depending on how many boundaries you have.

![image](https://github.com/djgaven588/FishMMO/assets/26828397/37772902-6c4a-42b5-a1f8-4fbdec787494)

## Making your own Boundary
If you would like to have a custom boundary that fits your situation best, you can do so very quickly. A note, boundaries are currently limited to AABB checks, so things such as spheres, or rotated boxes are currently not supported.

The only requirements for implementing your own Boundary are:
- Inherit from the ``IBoundary`` class. This includes a inheritance to MonoBehavior since these are placed in scene.
- Implement ``GetBoundaryOffset``, this needs to return the center point of your boundary.
- Implement ``GetBoundarySize``, this needs to return the size (2 * extents) of your boundary.

Both ``SceneBoundary`` and ``TerrainBoundary`` are good starting points for what your implementation should look like.

All scripts that inherit from ``IBoundary`` will be used when rebuilding your ``WorldSceneDetails``, so you do not need to tag or otherwise mark these, they'll be grabbed automatically.

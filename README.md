# Sierpinski pyramid

A Blender add-on that lets the user generate Sierpinski pyramid 3D fractals at chosen resolutions.

![image](Sierpinski/Sierpinski_render.png)

![image](Sierpinski/Sierpinski_render_2.png)

![video](Sierpinski/Sierpinski.mp4)

## User Documentation

### Installation
1. download the Sierpinski.zip file
2. open Blender
3. navigate to Edit -> Preferences -> Add-ons -> Install
4. navigate to the download location of the Sierpinski.zip file and select it
5. activate the add-on

### How to use
1. navigate to object -> add -> mesh
2. select Sierpinski
3. define object scale and fractal resolution in the menu that appears in the bottom left of the viewport

## Theoretical documentation

The Sierpinski pyramid is defined as a pyramid that is subdivided into 5 smaller pyramid, leaving the middle empty.\
The fractal is defined as follows:
1. start with a pyramid
2. subdivide it into 5 smaller pyramids
3. repeat step 2. infinitely ( in my implentation instead of infinity you define the level of recursion)

Hausdorff dimension is a measure of roughness, or more specifically, fractal dimension. For instance, the Hausdorff dimension of a single point is zero, of a line segment is 1, of a square is 2, and of a cube is 3. That is, for sets of points that define a smooth shape or a shape that has a small number of corners (the shapes of traditional geometry and science) the Hausdorff dimension is an integer agreeing with the usual sense of dimension, also known as the topological dimension. However, formulas have also been developed that allow calculation of the dimension of other less simple objects, where, solely on the basis of their properties of scaling and self-similarity, one is led to the conclusion that particular objects (including fractals) have non-integer Hausdorff dimensions.\
\
In order to calculate the Hausdorff dimension of a self-similar fractal we are going to need 2 values:\
N = number of self-similar objects (copies)\
S = scale factor of sub-objects\
Using these 2 numbers we can calculate the dimension of a self-similar fractal using the following formula:\
D = (log N)/(log S)\
Sierpinski pyramid splits into 5 smaller pyramids (N = 5), each being 1/2 the size of the original one (S = 2).
Thus the dimension of the Sierpinski pyramid is 2,3219.

## Programmers documentation

The creation of the resulting object is done recursively. Recursion depth is equal to the level of recursion you set when adding the object to the scene.
In short, as long as the level != 1 the program calculates location and size of all the subdivided pyramids and recurses deeper with the level decreased by 1.
Once level == 1 the pyramid object is created and on the way back out of the recursion all the sub-objects are joined into a single object, while also removing
any duplicate vertices.  
  
I do not recommend setting the level of recursion higher than 7 (actual limit being 8), because as with any fractal, the amount of detail increases significantly
with every level of resolution you add.

### Possible Improvements

As it stands, the program is very slow. Creating all the smaller objects, joining them and removing duplicate vertices gets very taxing on the performance. 
A solution to this would be to only go into recusion once instead of 5 times and each time simply copy and paste the result of the recursion 4 more times.
This would significantly increase the performance of the program, but the large memory requirement for all the generated vertices remains the same.  
  
Due to the fact that I couldn't get object duplication to work properly, due to the high vertex count already setting a limit on the recursion level and due to time constraints I have decided not to go back and rework the program using these improvements.

# Dodecahedron fractal

A Blender add-on that lets the user generate 3D dodecahedron fractals at chosen resolutions.

![image](Dodecahedron/dodecahedron_render.png)

![image](Dodecahedron/dodecahedron_render_2.png)

![video](Dodecahedron/Dodecahedron.mp4)

## User Documentation

### Installation
1. download the Dodecahedron.zip file
2. open Blender
3. navigate to Edit -> Preferences -> Add-ons -> Install
4. navigate to the download location of the Dodecahedron.zip file and select it
5. activate the add-on

### How to use
1. navigate to object -> add -> mesh
2. select Dodecahedron
3. define object scale and fractal resolution in the menu that appears in the bottom left of the viewport

## Theoretical documentation

A dodecahedron is a polyhedron with 12 flat faces. These faces are typically regular pentagons, meaning they have five sides of equal length. Each vertex of a dodecahedron connects three of these pentagonal faces.  
  
The Dodecahedron fractal is defined as a dodecahedron that is subdivided into 5 smaller dodecahedrons, leaving the middle empty.  
The fractal is defined as follows:
1. start with a dodecahedron
2. subdivide it into 20 smaller dodecahedrons
3. repeat step 2. infinitely (in my implentation instead of infinity you define the level of recursion)

Hausdorff dimension is a measure of roughness, or more specifically, fractal dimension. For instance, the Hausdorff dimension of a single point is zero, of a line segment is 1, of a square is 2, and of a cube is 3. That is, for sets of points that define a smooth shape or a shape that has a small number of corners (the shapes of traditional geometry and science) the Hausdorff dimension is an integer agreeing with the usual sense of dimension, also known as the topological dimension. However, formulas have also been developed that allow calculation of the dimension of other less simple objects, where, solely on the basis of their properties of scaling and self-similarity, one is led to the conclusion that particular objects (including fractals) have non-integer Hausdorff dimensions.\
\
In order to calculate the Hausdorff dimension of a self-similar fractal we are going to need 2 values:\
N = number of self-similar objects (copies)\
S = scale factor of sub-objects\
Using these 2 numbers we can calculate the dimension of a self-similar fractal using the following formula:\
D = (log N)/(log S)\
The dodecahedron splits into 20 smaller copies (N = 20), each being ~0,381966 the size of the original one (S = ~2,61803).
Thus the dimension of this dodecahedron fractal is rougly 3,1127.

## Programmers documentation

The dodecahedron is not a shape Blender recognises or one that you can easily create from the add mesh menu. For this reason I had to implement a function that can create a dodecahedron. This is done by adding an Icosphere object, beveling its edges and joining the resulting vertices together.  
  
The creation of the resulting object is done recursively. Recursion depth is equal to the level of recursion you set when adding the object to the scene.
In short, as long as the level != 1 the program calculates location and size of all the subdivided dodecahedrons and recurses deeper with the level decreased by 1. The subdivided dodecahedrons are all located on vertices of a slightly smaller dodecahedron. This makes it rather easy to find all the locations for the subdivided dodecahedrons. Once level == 1 the dodecahedron object is created and on the way back out of the recursion all the sub-objects are joined into a single object, while also removing any duplicate vertices.  
  
I do not recommend setting the level of recursion higher than 4 (actual limit being 5), because as with any fractal, the amount of detail increases significantly
with every level of resolution you add. Based on the increase of vertex count between levels and the fact that for level == 4 there are ~48,000 vertices I predict that there would be ~700,000 vertices for level == 5.

### Possible Improvements

As it stands, the program is very slow. Creating all the smaller objects, joining them and removing duplicate vertices gets very taxing on the performance. 
A solution to this would be to only go into recusion once instead of 5 times and each time simply copy and paste the result of the recursion 4 more times. It would also help to copy and paste the dodecahedron object instead of constantly adding icospheres, beveling and removing their vertices.
This would significantly increase the performance of the program, but the large memory requirement for all the generated vertices remains the same.  
  
Due to the fact that I couldn't get object duplication to work properly, due to the high vertex count already setting a limit on the recursion level and due to time constraints I have decided not to go back and rework the program using these improvements.

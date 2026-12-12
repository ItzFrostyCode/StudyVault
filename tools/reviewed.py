"""
Corrections made by reading the handouts one by one (2026-12-11). build.py applies them and stops if any
answer or definition below is not in the handout it is filed under.

DROP   term questions that were not real definitions
FIX    term answer -> {'a': better answer, 'q': better prompt}
ADD    definitions the automatic reading got wrong or missed: (answer, prompt with _____)
LISTS  every enumeration, hand-traced: (prompt, [items]). They replace the automatic ones.
PICTURE_TABLES  tables printed as pictures, typed in from the picture: (caption they sit above, rows, note).
                Shown in Read handout only; questions never come from them.
"""

# Tables that are pictures in the PDF (no text to extract), typed in from the picture (2026-12-12).
PICTURE_TABLES = {
    'f90a6e9e3b': [  # IT Service Systems Economics Part I, page 3: bar chart "Top global IT service players in projected revenues"
        ('Table 1. Projected revenues per IT service market in 2023',
         [['Country', 'IT Consulting & Implementation', 'BPO', 'IT Outsourcing', 'Other IT Services'],
          ['US', '24.5', '127.9', '168', '134.3'],
          ['UK', '4.7', '24.04', '32', '25.47'],
          ['Japan', '4.4', '21.96', '33', '23.96'],
          ['China', '4.4', '23.13', '26', '19.75'],
          ['Germany', '3.5', '14.48', '45', '18.17']],
         'Revenue in billions (US$), as labelled on the chart. The chart labels Germany\u2019s IT Outsourcing 45, '
         'but the handout text says $25 billion, which matches Germany\u2019s $61 billion total.'),
    ],
    '31d4655710': [  # Compute Cloud Services, page 6: "Comparisons Between a BMS, ECS, and Physical Server"
        ('A lack of flexibility is the main problem with physical servers',
         [['Item', 'BMS', 'ECS', 'Physical Server'],
          ['Physical resources', 'Exclusive', 'Shared', 'Exclusive'],
          ['Application scenarios', 'Mission-critical applications or services that require high performance',
           'General-purpose and specific services', 'Traditional services'],
          ['Provisioning', 'Flexible', 'Flexible', 'Inflexible'],
          ['Advanced features', 'Automatic provisioning, automatic O&M, VPC interconnection, and interconnection with shared storage',
           'Automatic provisioning, automatic O&M, VPC interconnection, and interconnection with shared storage', 'Traditional features']],
         ''),
    ],
}

# Titles as printed on the handout where the file name differs.
TITLES = {'aef0b80e76': 'Textures, Lighting, and Shadows', 'e9aa0c591e': 'Gameplay'}

DROP = {
    'cd40bbbbe0': ['Security services'],  # blank inside 'Host Security Service'; asked in questions_nt2.py
    '31d4655710': ['Security'],  # blank inside 'security group rules'; asked in questions_nt2.py
    '9e38bb3330': ['Host machine', 'Image', 'Elastic Cloud Server (ECS)'],  # garbled or repeated blanks; asked in questions_nt2.py
    '60156e04c5': ['Goal of privacy by design', 'Privacy protection of PII', 'Full functionality', 'End-to-end security', 'Privacy requirements', 'Security controls', 'Privacy controls', 'Privacy engineering', 'Security risk assessment', 'Privacy impact assessment (PIA)', 'Privacy as the default', 'Privacy embedded into the design', 'Visibility and transparency', 'Respect for user privacy'],  # weak or asked in questions_ias.py
    '6e51b24fe9': ['Data privacy and data security', 'Protective measures', 'Data privacy'],  # weak blanks; asked in questions_ias.py
    'f90a6e9e3b': ['Data'],  # vague; asked in questions_itsm.py
    '99e1f55287': ['Computer'],  # badly masked; asked in questions_gd.py
    '73c7841a3a': ['DirectX API & High-Level Shading Language (HLSL)', 'Metal API & Metal Shading Language'],  # asked in questions_cgp.py with look-alike choices
    'bfa3cb7c85': ['Nodes', 'Child nodes'],                      # labels of a sample tree
    '5f40850550': ['Initial coordinates of an object'],          # a sample problem
    '018ff0093f': ['Common issues in RTS games'],
    '2cd0d6e06f': ['Story Elements', 'Middle (Act II)', 'End (Act III)'],  # the two acts are asked in questions_gd.py
    '84281ed90e': ['Flow'],
    '08b244e05b': ['Influence on how an organization'],
    '7fa1feb742': ['Message traffic'],
    'd309977729': ['Web application privacy', 'Web'],  # 'Web' was a double blank; asked in questions_ias.py
    'beba83bccf': ['Utilization of devices', 'Guidance', 'Review'],  # blanks inside other words; asked in questions_nt2.py
}

FIX = {
    'baa9953aef': {'Window': {'q': '_____ is a graphical interface element that displays an application’s content.'}},
    '0b7cd490c2': {
        'Vector subtraction': {'q': '_____ is the same as addition with a negated second vector.'},
        'Transpose of a matrix': {'q': '_____ is computed by interchanging its rows and columns.'},
    },
    'e9aa0c591e': {'Implicit loss condition': {'q': '_____ is common in games that require competition between the player and other players or non-player characters (NPCs).'}},
    '60156e04c5': {'Information privacy generally': {'a': 'Information privacy', 'q': '_____ generally pertains to what is known as personally identifiable information (PII).'}},
    'd309977729': {'Public application stores (public app stores)': {
        'q': '_____ include native app stores; these are digital distribution services operated and developed by mobile OS vendors.',
        's': 'Public application stores (public app stores): Public app stores include native app stores; these are digital distribution services operated and developed by mobile OS vendors.'}},
    '9e38bb3330': {'Portability across clouds and OSs': {'q': 'Containers can run on Ubuntu, RHEL, CoreOS, Google Kubernetes Engine, physical servers, etc.'}},
    'c6eae8450d': {
        'KPI 1': {'a': 'Number of Implemented Preventative Measures', 'q': 'This charts the number of security measures that have been implemented based on perceived vulnerability or a known or successful intrusion attempt.'},
        'KPI 2': {'a': 'Implementation Duration', 'q': 'This tracks the time between the point a justified security concern is identified and the point in time when a resolution is placed.'},
        'KPI 3': {'a': 'Number of High-Risk Security Incidents', 'q': 'This tracks the number of security incidents and them with a specific severity level.'},
        'KPI 4': {'a': 'Number of Security-Related Downtimes', 'q': 'This tracks the number of downtimes that prevented service from being available to customers due to security concerns.'},
        'KPI 5': {'a': 'Number of Security Tests', 'q': 'This tracks the number of proactive steps taken that measure existing data security, such as tests and training.'},
        'KPI 6': {'a': 'Number of Identified Shortcomings During Security Tests', 'q': 'This takes the measurements in KPI 5 and plots them against the identified shortcomings during the tests.'},
    },
}

ADD = {
    'aef0b80e76': [
        ('texture coordinate', 'Each vertex should have a _____ that specifies what part of the texture image to sample from.'),
        ('sampling', 'The process of retrieving the texture color using texture coordinates is known as _____.'),
        ('(0,0)', 'Texture coordinates start at _____ for the lower-left corner of a texture image'),
        ('repeat the texture images', 'If you specify coordinates out of this range, the default behavior of OpenGL is to _____.'),
        ('texels', 'the pixels of the texture (_____) are usually not precisely the same size as the pixels in the rendered image of the scene.'),
        ('mipmapping', 'To solve this issue, OpenGL makes use of _____.'),
        ('mipmap', 'A _____ is a collection of texture images where each subsequent texture is twice as small compared to the previous one.'),
        ('texture object', 'In OpenGL, a _____ is a data structure that stores pixel data from an image.'),
        ('Phong model', 'One of the most commonly used illumination models is the _____'),
        ('point light', 'A _____ simulates rays of light emitted from a single point in all directions and incorporates attenuation.'),
        ('Attenuation', '_____ is the decrease in intensity as the distance between the light source and the surface increases.'),
        ('directional light', 'A _____ simulates a distant light source such as the sun'),
        ('shading', 'the colors on a surface may be brighter or dimmer, depending on the angle at which the light rays meet the surface. This effect is called _____.'),
        ('Shadows', '_____ are areas hidden from the light source.'),
        ('shadow pass', 'The data required for creating shadows will be gathered in a rendering pass called a _____.'),
        ('shadow mapping', "One technique to implement shadows is _____, in which the scene is rendered from the light's point of view."),
    ],
    'bfa3cb7c85': [
        ('scene graph', 'At the heart of a 3D graphics framework is a _____: a data structure that organizes the contents of a 3D scene using a hierarchical or tree-like structure.'),
        ('tree', 'A _____ represents a hierarchical nature of structure in a graphical form.'),
        ('nodes', 'It consists of elements called _____, with each node links to its successors.'),
        ('child nodes', 'The successors of a node are its _____'),
        ('parent', 'the predecessor of a node is called its _____.'),
        ('root node', 'Each child node has exactly one (1) parent except for a special node called the _____.'),
        ('model matrix', 'The accumulated transformations applied to an object are stored as the product of the corresponding matrices, which is a single matrix called the _____ of the object.'),
        ('transform', 'These three (3) are collectively referred to as the _____ of the object.'),
        ('world transformation', 'The transform of an object relative to the root of the scene graph, often called a _____'),
        ('vertex array object (VAO)', 'Each mesh shall store a reference to a _____.'),
        ('Geometry class', 'This will allow geometric objects to be reused and rendered with different materials in different meshes. The class representing the vertex-related properties of each mesh (ex. _____ shall store Attribute objects'),
        ('Material class', 'The class representing the general appearance of an object (ex. _____) shall serve as a repository'),
        ('render settings', 'The _____ are the properties which are set by calling functions, such as the type of geometric primitives (points, lines, or triangles), point size, line width, and so forth.'),
    ],
    '5f40850550': [
        ('translation vector', 'A _____, also called a shift vector, defines the distance to move an object’s coordinate.'),
        ('frustum', 'In a perspective projection, the shape of the viewable region is called a _____ or truncated pyramid.'),
        ('near and far distances', 'The _____ refer to distances from the viewer (along the z-axis).'),
        ('angle of view', 'The _____ measures how much of the scene is visible to the viewer. It is defined as the angle between the top and bottom planes of the frustum'),
        ('aspect ratio', 'The _____ is used to specify the shape of the frustum'),
        ('projection window', 'points in space (within the frustum) are mapped to points in the _____: a flat rectangular region in space corresponding to the rendered image that will be displayed on the computer screen.'),
    ],
    '0b7cd490c2': [
        ('point', 'A _____ p = (x, y) refers to a location in space, specified relative to a coordinate system.'),
        ('vector', 'A _____ v = 〈m, n〉 refers to a displacement—an amount of change in each coordinate—and is typically drawn as an arrow pointing along the direction of displacement.'),
        ('standard position', 'A vector whose initial point is located at the origin (when a coordinate system is specified) is said to be in _____.'),
        ('scalars', 'Individual numbers (that are not part of a point or vector) are often called _____.'),
        ('Pythagorean theorem', 'you can determine the length/magnitude of a vector using the _____.'),
        ('identity matrix', 'The _____ contains all zeros, with ones along the diagonal. Any point or matrix multiplied by the _____ is unchanged.'),
        ('scalar multiplication', 'You can multiply a scalar by each element of the matrix using the dot operator. This is known as _____.'),
        ('same number of dimensions', 'Matrices can be added or subtracted only when they have the _____.'),
        ('number of columns on the left-hand side matrix is equal to the number of rows on the right-hand side matrix', 'In matrix multiplication, you can only multiply matrices if the _____.'),
    ],
    'baa9953aef': [
        ('pygame.display.set_mode()', 'To set up a window using Pygame, use the _____ method.'),
        ('point', 'A _____ is a location in space. It is the most basic graphical element.'),
        ('main()', 'Every shader must contain a _____ function.'),
        ('void', 'The _____ keyword indicates that no values are returned, and the main function requires no parameters.'),
        ('gl_Position', 'The purpose of the vertex shader is to set up the _____ variable, a special, global, and built-in GLSL variable.'),
        ('vector data types', 'GLSL has _____, which are often used for storing values that indicate positions, colors, and texture coordinates.'),
        ('fourth parameter (w)', 'The _____ is used to manipulate the clipping of the vertex position in the 3D space. Its default value is 1.0.'),
        ('glVertex3f', 'Each of the triangle’s vertices is specified by a call to the function _____.'),
        ('glBegin', 'The parameter to _____ tells which type of primitive is being drawn.'),
        ('Uniform variables', '_____ are global variables that can be accessed by the vertex shader or the fragment shader, and whose values are constant while each shape is being drawn'),
        ('glGetUniformLocation', 'The _____ functionreturns a value used to reference a uniform variable'),
        ('-1', 'If the variable is not declared or not used in the specified program, _____ is returned.'),
        ('Keydown events', '_____ occur the moment a key is initially pressed'),
        ('keyup events', '_____ occur the moment the key is released.'),
        ('discrete', 'An event is said to be _____ if it happens once at an isolated point in time.'),
        ('continuous', 'It is said to be _____ if it continues happening during an interval of time.'),
    ],
    '73c7841a3a': [
        ('raster', 'Rendering a scene produces a _____.'),
        ('pixels', 'A raster is an array of _____ (picture elements) displayed on a screen, arranged in a grid with two (2) dimensions.'),
        ('triples of floating-point numbers between 0 and 1', 'Pixels specify colors using _____, which represent the amount of red, green, and blue light existing in a color'),
        ('Resolution', '_____ is the number of pixels in the raster'),
        ('precision', '_____ is the number of bits used for each pixel.'),
        ('buffer', "A _____ (or data _____, or _____ memory) is a part of a computer's memory that serves as temporary storage for data while being moved from one location to another."),
        ('framebuffer', 'Pixel data is stored in a region of memory called the _____.'),
        ('color buffer', 'At a minimum, the framebuffer must contain a _____, which stores RGB values.'),
        ('depth buffer', 'A _____ stores distances from points on scene objects to the virtual camera.'),
        ('stencil buffer', 'framebuffers may contain a buffer called a _____, which may be used to store values used in generating advanced effects, such as shadows, reflections, or portal rendering.'),
        ('frame', 'Animations consist of a sequence of images quickly displayed. Each of the images that is displayed is called a _____.'),
        ('frame rate', 'The speed or rate at which these images appear is called the _____ and is measured in frames per second (FPS).'),
        ('Graphics Processing Unit (GPU)', 'The _____ features a highly parallel structure that makes it more efficient than CPUs for rendering computer graphics.'),
        ('shaders', 'Programs run by GPUs are called _____.'),
        ('application programming interface (API)', 'Shader programming languages implement an _____, which defines a set of commands, functions, and protocols that can be used in interacting with an external system such as the GPU.'),
        ('OpenGL', '_____ is the most widely adopted graphics API.'),
        ('vertex shader', 'determining the position of each vertex of the geometric shapes to be rendered, implemented by a program known as _____'),
        ('fragment shader', 'determining the color of each pixel in the rendered image, involving a program called a _____'),
        ('vertex buffer objects (VBOs)', 'The vertex attribute data is stored in GPU memory buffers called _____'),
        ('texture buffers', 'images to be used as textures are stored in _____.'),
        ('vertex array objects (VAOs)', 'These sets of associations can be managed using _____.'),
        ('mesh', 'The shape of a geometric object is defined by a _____, a collection of points that are grouped into lines or triangles.'),
        ('vertex', 'The properties or attributes that are specific to rendering each individual point are grouped together into a data structure called a _____.'),
        ('Texture coordinates (or UV coordinates)', '_____, which indicate a point in an image that is mapped to the vertex'),
        ('normal vector', 'A _____, which indicates the direction perpendicular to a surface and is typically used in lighting calculations'),
        ('world space', 'The coordinates expressed from this frame of reference are in _____. In _____, the origin is at the center of the scene.'),
        ('view space', 'Coordinates in this context are said to be in _____.'),
        ('clip space', 'coordinates expressed at this stage are in _____.'),
        ('line strip', 'They could also be grouped in overlapping pairs, such as (A, B), (B, C), (C, D), (D, E), (E, F), producing a set of connected line segments (called a _____).'),
        ('primitive assembly', 'The process of grouping points into geometric primitives is termed _____.'),
        ('fragment', 'A _____ is a collection of data used to determine the color of a single pixel in a rendered image.'),
        ('raster position', 'The data stored in a fragment always includes the _____, also called pixel coordinates.'),
    ],
    '018ff0093f': [('Micromanagement', '_____—the process of rapidly balancing sets of resources (troops) containing several features.')],
    '08b244e05b': [
        ('Influence on how an organization is seen', 'There are efforts put into play in creating an organization’s brand, but it is only put to the test based on how customers are treated and their overall experience.'),
        ('Influence on how employees feel about their jobs', 'A service culture can turn its employees into advocates of the organization in ways that address fair wages and reasonable working conditions.'),
    ],
    'd02ec6779c': [
        ('Start Where You Are', 'This does not mean resetting everything from the start. This means focusing on what is already available and improving that existing system.'),
        ('Keep it Simple and Practical', 'This is a reminder to not over-complicate anything to be done.'),
    ],
    '0f4c88662f': [('Knowledge Gap', '_____ exists between customers’ real expectations and the provider’s understanding or perceptions of those expectations.')],
    '6e51b24fe9': [
        ('Accuracy', '_____ relates to the responsibility of those who collect data to ensure that the data is correct.'),
        ('Property', '_____ relates to who owns the data.'),
        ('Access', '_____ relates to the responsibility of those who have data to control who can use that data.'),
    ],
}

LISTS = {
    '3077684dde': [
        ('Enumerate the two factors that contribute to privacy impact.', ['Prejudicial potential', 'Level of identification']),
        ('Enumerate the levels of the Cybersecurity Learning Continuum the handout describes.', ['Awareness', 'Cybersecurity essentials', 'Role-based training', 'Education/certification']),
    ],
    '73c7841a3a': [
        ('Enumerate the buffers a framebuffer contains or may contain.', ['color buffer', 'depth buffer', 'stencil buffer']),
        ('Enumerate the additional data a vertex often includes.', ['A color to be used when rendering the point', 'Texture coordinates (or UV coordinates)', 'A normal vector']),
        ('Enumerate the types of geometric primitives.', ['points', 'lines', 'triangles']),
       
        ('Enumerate the major areas of computer graphics.', ['Modeling', 'Rendering', 'Animation']),
        ('Enumerate the four stages of the pipeline model used in OpenGL.', ['Application', 'Geometry Processing', 'Rasterization', 'Pixel Processing']),
        ('Enumerate the APIs and shader languages the handout lists.', ['DirectX API & High-Level Shading Language (HLSL)', 'Metal API & Metal Shading Language', 'OpenGL (Open Graphics Library) API & OpenGL Shading Language (GLSL)']),
        ('Enumerate what is performed during the application stage.', ['Creating a window where the rendered graphics will be displayed', 'Reading data required for the rendering process', 'Sending data to the GPU']),
    ],
    'baa9953aef': [
        ('Enumerate the GLSL vector data types for vectors consisting of floats.', ['vec2', 'vec3', 'vec4']),
       
        ('Enumerate the phases of an interactive and graphics-based windowed application.', ['Startup', 'Main Loop', 'Shutdown']),
        ('Enumerate the three substages of the Main Loop.', ['Process Input', 'Update', 'Render']),
    ],
    '0b7cd490c2': [('Enumerate the parts or properties of a vector listed under Vectors.', ['Initial point or tail', 'Terminal point or head', 'Length or magnitude'])],
    '5f40850550': [
        ('Enumerate the three basic geometric transformations in computer graphics.', ['Scaling', 'Translation', 'Rotation']),
        ('Enumerate the three types of rotation in 3D.', ['x-axis rotation', 'y-axis rotation', 'z-axis rotation']),
        ('Enumerate the four parameters that define the shape of a frustum.', ['near distance', 'far distance', '(vertical) angle of view', 'aspect ratio']),
    ],
    'bfa3cb7c85': [
        ('Enumerate what the classes that extend the scene graph node class represent.', ['Root node', 'Interior nodes used for grouping purposes', 'Nodes corresponding to objects that can be rendered', 'Virtual camera for rendering the point of view', 'Virtual light source that affects the shading and shadows', 'The general shape and other vertex-related properties of each mesh', 'The general appearance of an object', 'The general initialization tasks and image rendering']),
        ('Enumerate the three types of information the Material class stores.', ['shader code', 'Uniform objects', 'render settings']),
        ('Enumerate the three required uniform variables whose values are stored outside the material.', ['transformation of a mesh', 'transformation of the virtual camera', 'perspective transformation']),
       
        ('Enumerate the three items the scene graph node class (ex. Object3D) shall contain.', ['A matrix to store its transform data', 'A list of references to child objects', 'A reference to a parent object']),
        ('The transform of an object refers to which three things?', ['location', 'orientation', 'scale']),
    ],
    'aef0b80e76': [('Enumerate the types of lighting that may be used when rendering an object.', ['Ambient lighting', 'Diffuse lighting', 'Specular lighting'])],
    '99e1f55287': [
        ('Enumerate the various game platforms.', ['Arcade', 'Console', 'Computer', 'Online', 'Handheld', 'Mobile', 'Tabletop']),
        ('Enumerate the three basic time intervals used in games.', ['Turn-based', 'Real-time', 'Time-limited']),
        ('Enumerate the player modes.', ['Single player', 'Two-player', 'Local multiplayer', 'LAN-based multiplayer', 'Online multiplayer']),
    ],
    '018ff0093f': [
        ('Enumerate the purposes games are developed for.', ['Entertainment', 'Social', 'Educational', 'Recruitment & Training', 'Health & Fitness', 'Consciousness & Change', 'Aesthetics & Creativity', 'Marketing & Advertising']),
        ('Enumerate the action sub-genres.', ['Platformer', 'Shooters', 'Racing', 'Fighting']),
        ('Enumerate the two kinds of shooters.', ['First-person shooters', 'Third-person shooters']),
        ('Enumerate the types of simulation games.', ['Vehicle Simulations', 'Sports and Participatory Simulations', 'Process Simulations (Construction & Management)']),
        ('Enumerate the two kinds of strategy games.', ['Turn-Based Strategy (TBS)', 'Real-Time Strategy']),
        ('Enumerate the variations in the MMO genre.', ['massively multiplayer online role-playing games (MMORPG)', 'massively multiplayer first-person shooters (MMOFPSs)', 'massively multiplayer real-time strategy games (MMORTSs)']),
    ],
    '6d0e9cafd6': [
        ('Enumerate the four MBTI dichotomies.', ['Extrovert (E) vs. Introvert (I)', 'Sensing (S) vs. Intuitive (N)', 'Thinking (T) vs. Feeling (F)', 'Judging (J) vs. Perceiving (P)']),
        ('Enumerate the statistical information included in the demographics of players.', ['gender', 'age', 'income level', 'education level', 'marital status', 'ethnicity', 'religion']),
        ('Enumerate the four generations of players currently in the United States.', ['Silent Generation', 'Boom Generation', 'Generation X', 'Millennial Generation']),
    ],
    '2cd0d6e06f': [
        ('Enumerate the three acts of the three-act plot structure.', ['Beginning (Act I)', 'Middle (Act II)', 'End (Act III)']),
        ('Enumerate the story elements.', ['premise', 'backstory', 'synopsis', 'theme', 'setting']),
        ('Enumerate the types of evil antagonists.', ['transformational', 'mistaken', 'exaggerated', 'realistic']),
        ('Enumerate the five character development levels.', ['Intrapersonal', 'Interpersonal', 'Team', 'Community', 'Humanity']),
    ],
    'e9aa0c591e': [
        ('Enumerate the two types of loss conditions.', ['implicit', 'explicit']),
        ('Enumerate the interactivity modes.', ['Player-to-Game', 'Player-to-Player', 'Player-to-Developer']),
        ('Enumerate the items listed under Game Theory.', ['Zero-Sum', 'Non-Zero Sum', 'Prisoner’s Dilemma']),
        ('Enumerate the items listed under Challenges.', ['Explicit', 'Implicit', 'Perfect Information', 'Imperfect Information', 'Intrinsic Knowledge', 'Extrinsic Knowledge', 'Spatial Awareness', 'Resource Management', 'Reaction Time']),
        ('Enumerate the goals within the game that challenges can be applied to.', ['Advancement', 'Race', 'Analysis', 'Exploration', 'Conflict', 'Capture', 'Chase', 'Organization', 'Escape', 'Taboo', 'Construction', 'Solution', 'Outwit']),
        ('Enumerate what gameplay needs to provide to set up a balanced system.', ['Consistent challenges', 'Perceivably fair playing experiences', 'Lack of stagnation', 'Lack of trivial decisions', 'Difficulty levels']),
    ],
    '84281ed90e': [
        ('Enumerate what to consider when designing levels.', ['goal', 'flow', 'duration', 'availability', 'relationships', 'difficulty']),
        ('Enumerate the items listed under Time.', ['Authentic', 'Limited', 'Player-Adjusted', 'Altered']),
        ('Enumerate the game-world perspectives the handout describes.', ['Omnipresent', 'Aerial (Top-Down)', 'Isometric', 'Side-Scrolling (or Flat/Side View)']),
        ('Enumerate what Space incorporates.', ['perspective', 'scale', 'boundaries', 'structures', 'terrain', 'objects', 'style']),
    ],
    'a2b42c6336': [
        ('Enumerate the four IHIP characteristics of a service.', ['Intangibility', 'Heterogeneity', 'Inseparability', 'Perishable']),
        ('Enumerate the critical benefits of ITSM.', ['Business Alignment', 'Increased Productivity', 'Satisfied End-users', 'Improved Problem-solving', 'Compliance']),
        ('Enumerate the categories of ITSM tools.', ['Service Desks', 'Helpdesks']),
        ('Enumerate the requirements for choosing ITSM tools.', ['Understanding the Team’s Goals and Needs', 'Testing the Interface', 'Focusing on Scalability', 'Exploring the Reporting Features', 'Checking the Vendor’s Reliability and Support']),
        ('Enumerate the ITSM software.', ['SolarWinds Service Desk', 'SolarWinds Web Help Desk', 'Zabbix', 'Jira Service Desk', 'Zendesk Suite']),
    ],
    '229cfcc1d3': [
        ('Enumerate the five components of the virtual value chain.', ['Gather', 'Organize', 'Select', 'Synthesize', 'Distribute']),
        ('Enumerate the four stages of the virtual value chain.', ['New Processes', 'New Knowledge', 'New Services', 'New Relationships']),
        ('Enumerate the limits in the use of information.', ['Invasion of Privacy', 'Data Security', 'Reliability', 'Fairness']),
        ('Enumerate the sub-units of Service Strategy.', ['Strategy Management for IT Services', 'Service Portfolio Management', 'Demand Management', 'Business Relationship Management']),
        ('Enumerate the sub-units of Service Design.', ['Service Level Management', 'Risk Management', 'Capacity Management', 'Availability Management', 'Compliance Management', 'Supplier Management']),
        ('Enumerate the sub-units of Service Transition.', ['Change Management', 'Release & Deployment Management', 'Service & Validation Testing', 'Service Assets & Configuration Management', 'Knowledge Management']),
        ('Enumerate the sub-units listed under Service Operation.', ['Event Management', 'Incident Management', 'Request Fulfillment', 'Access Management', 'Problem Management', 'IT Operations Control']),
        ('Enumerate the aspects of Continual Service Improvement (CSI).', ['Service Review', 'Process Evaluation', 'Definition of CSI Initiatives']),
    ],
    'd02ec6779c': [
        ('Enumerate the seven ITIL guiding principles.', ['Focus on Value', 'Start Where You Are', 'Progress Iteratively with Feedback', 'Collaborate and Promote Visibility', 'Think and Work Holistically', 'Keep it Simple and Practical', 'Optimize and Automate']),
        ('Enumerate the three elements that support and enable DevOps.', ['People', 'Process', 'Technology']),
        ('Enumerate the roles in the sample DevOps team.', ['Product Owner', 'Developer', 'Tester', 'Architect', 'IT Security']),
        ('Enumerate what the CI/CD pipeline consists of.', ['Continuous Integration', 'Continuous Delivery', 'Continuous Deployment']),
        ('Enumerate the DevOps principles known as CALMS.', ['Culture', 'Automation', 'Lean', 'Measurement', 'Sharing']),
    ],
    'c6eae8450d': [
        ('Enumerate the industries the handout discusses under ITSM in Various Industries.', ['Entertainment', 'Education', 'Finance', 'Government', 'Healthcare', 'Retail']),
        ('Enumerate the benefits of IT governance.', ['Measuring Performance', 'Budgetary Matters', 'Disaster Planning', 'Reputation']),
        ('Enumerate the six Security KPIs.', ['Number of Implemented Preventative Measures', 'Implementation Duration', 'Number of High-Risk Security Incidents', 'Number of Security-Related Downtimes', 'Number of Security Tests', 'Number of Identified Shortcomings During Security Tests']),
    ],
    'f90a6e9e3b': [
        ('Enumerate the four IT service markets in the Philippines.', ['IT Consulting and Implementation', 'Business Process Outsourcing', 'IT Outsourcing', 'Other IT Services']),
        ('Enumerate the key players in the global IT service systems industry the handout breaks down.', ['United States', 'United Kingdom', 'Japan', 'China', 'Germany']),
    ],
    '08b244e05b': [
        ('Enumerate the three basic questions about the customer’s expectations.', ['What is the expected service, and how is it delivered?', 'How is the service used?', 'How much does the service cost?']),
        ('Enumerate the two basic questions about the IT department’s capability.', ['How is the service supported?', 'How is the service delivered?']),
        ('Enumerate the influences of service culture.', ['how an organization is seen', 'Operation’s Effectiveness', 'how employees feel about their jobs', 'how operation learns and adapts']),
        ('Enumerate the external roles in ITSM.', ['IT Service Consumers', 'Prospects', 'External Suppliers']),
    ],
    '0f4c88662f': [
        ('Enumerate the two types of touch points.', ['Acquisition Touch Points', 'Utilization Touch Points']),
        ('Enumerate the three core steps of orchestration.', ['Selecting Team Members', 'Assigning Team Roles', 'Building Team Cohesion']),
        ('Enumerate the six value gaps.', ['Knowledge Gap', 'Translation/Specification Gap', 'Performance/Service Delivery Gap', 'Communication Gap', 'Perception Gap', 'Satisfaction/Service Quality Gap']),
    ],
    'ae3c30e3fa': [
        ('Enumerate the three main IT infrastructure components.', ['Hardware', 'Software', 'Network']),
        ('Enumerate the types of IT infrastructure.', ['Traditional', 'Cloud', 'Hyperconverged']),
        ('Enumerate the three broad categories of infrastructure management.', ['Storage Management', 'Systems Management', 'Network Management']),
        ('Enumerate the other responsibilities of an IT infrastructure manager.', ['System Security', 'Standards and Procedures', 'Performance Monitoring', 'Documentation and Reporting', 'System Development']),
    ],
    '6e51b24fe9': [
        ('Enumerate the three primary privacy issues.', ['Accuracy', 'Property', 'Access']),
        ('Enumerate the three elements of data security (CIA Triad).', ['Confidentiality', 'Integrity', 'Availability']),
        ('Enumerate the three key elements of data privacy.', ['Right of an individual to be left alone and have control over their data', 'Procedures for proper handling, processing, collecting, and sharing of personal data', 'Compliance with data protection laws']),
        ('Enumerate the data types information privacy relates to.', ['Internet privacy', 'Financial privacy', 'Medical privacy']),
    ],
    '60156e04c5': [
        ('Enumerate the two new concepts that emerged for dealing with the privacy of PII.', ['privacy by design', 'privacy engineering']),
        ('Enumerate the foundational principles of Privacy by Design.', ['Proactive, not reactive; preventive, not remedial', 'Privacy as the default', 'Privacy embedded into the design', 'Full functionality', 'End-to-end security', 'Visibility and transparency', 'Respect for user privacy']),
        ('Enumerate the primary goals of privacy engineering.', ['Incorporate functionality and management practices to satisfy privacy requirements', 'Prevent compromise of PII', 'Mitigate the impact of breach of personal data']),
        ('Enumerate the four steps of the risk management process.', ['Assess risk based on assets, threats, vulnerabilities, and existing controls', 'Identify potential security controls to reduce risk', 'Allocate resources, roles, and responsibilities and implement controls', 'Monitor and evaluate risk treatment effectiveness']),
    ],
    '7fa1feb742': [
        ('Enumerate the security objectives the handout describes.', ['Confidentiality', 'Integrity', 'Availability', 'Authenticity', 'Accountability']),
        ('Enumerate the two concepts covered by Integrity.', ['Data integrity', 'System integrity']),
        ('Enumerate the two types of passive attacks.', ['release of message contents', 'traffic analysis']),
        ('Enumerate the four categories of active attacks.', ['replay', 'masquerade', 'modification of messages', 'denial of service']),
        ('Enumerate the security services listed (Torra, 2018).', ['Authentication service', 'Access control', 'Data confidentiality', 'Data integrity', 'Nonrepudiation', 'Availability service']),
    ],
    'd309977729': [
        ('Enumerate the classification of web security and privacy issues.', ['Web server security and privacy', 'Web application security and privacy', 'Web browser security and privacy']),
        ('Enumerate the elements in the mobile ecosystem.', ['Cellular and Wi-Fi infrastructure', 'Public application stores', 'Device and OS vendor infrastructure', 'Enterprise mobility management systems']),
        ('Enumerate the two areas the threats to online privacy are divided into.', ['web application privacy', 'mobile app privacy']),
        ('Enumerate the OWASP top 10 privacy risks in web applications.', ['Web application vulnerabilities', 'User-side data leakage', 'Insufficient data breach response', 'Insufficient deletion of personal data', 'Non-transparent policies, terms, and conditions', 'Collection of data not required for the primary purpose', 'Sharing of data with a third party', 'Outdated personal data', 'Missing or insufficient session expiration', 'Insecure data transfer']),
        ('Enumerate the threats against vulnerable mobile applications.', ['Insecure network communications', 'Web browser vulnerabilities', 'Vulnerabilities in third-party libraries']),
    ],
    '0948bfd294': [
        ('Enumerate the powers of the National Privacy Commission.', ['Monitor and ensure compliance with the DPA', 'Receive and resolve complaints and institute investigations', 'Issue cease and desist orders and impose a temporary or permanent ban on personal information processing', 'General authority to compel any entity, public or private, to abide by its orders', 'Recommend the prosecution and imposition of penalties specified in the DPA to the Department of Justice']),
        ('Enumerate the acts for which the Data Privacy Law penalty can be applied.', ['Unauthorized processing of personal and sensitive information', 'Accessing personal information and sensitive personal information due to negligence', 'Improper disposal of personal information and sensitive personal information', 'Processing of personal information for unauthorized purposes', 'Unauthorized access or intentional breach', 'Concealment of security involving sensitive personal information', 'Malicious disclosure', 'Unauthorized disclosure']),
    ],
    'beba83bccf': [
        ('Enumerate the characteristics of cloud computing listed after its definition.', ['Broad network access', 'Fast and elastic scaling', 'On-demand self-service', 'Resource pooling', 'Metered services']),
        ('Enumerate the five main benefits of cloud computing.', ['On-demand self-service', 'Broad network access', 'Resource pooling', 'Quick deployment and auto scaling', 'Metered services']),
        ('Enumerate the deployment models for cloud computing.', ['Private cloud', 'Public cloud', 'hybrid cloud']),
        ('Enumerate the service models for cloud computing.', ['Infrastructure as a Service (IaaS)', 'Platform as a Service (PaaS)', 'Software as a Service (SaaS)']),
        ('Enumerate the eight common characteristics of cloud computing.', ['Massive scale', 'Homogeneity', 'Virtualization', 'Elastic computing', 'Low-cost software', 'Geographic distribution', 'Service orientation', 'Advanced security technology']),
        ('Enumerate the four steps listed under E-Gov Cloud Online Services.', ['Guidance', 'Handling', 'Review', 'Collaboration']),
    ],
    '9e38bb3330': [
        ('Enumerate the storage services.', ['Block storage', 'File storage', 'Object storage']),
        ('Enumerate the main features of virtualization.', ['Partitioning', 'Isolation', 'Encapsulation', 'Independence']),
        ('Enumerate the benefits that made containers popular.', ['Agile building and deployment of applications', 'Consistent development, integration, and deployment', 'Portability across clouds and OSs', 'Application-centered management', 'Loosely coupled, distributed, elastic, independent microservices', 'Isolated resources', 'High resource utilization']),
        ('Enumerate the basic concepts of conventional networks.', ['Broadcast and unicast', 'Router', 'Default gateway', 'Virtual Local Area Network (VLAN)']),
        ('Enumerate the HUAWEI CLOUD container services.', ['Cloud Container Engine (CCE)', 'Cloud Container Instance (CCI)', 'SoftWare Repository for Container (SWR)']),
    ],
    '31d4655710': [
        ('Enumerate the advantages of ECS.', ['A variety of specifications to choose from', 'A wide range of available images', 'Different types of EVS disks', 'Flexible billing', 'Reliable data', 'Security', 'Flexible, easy-to-use', 'Highly efficient O&M', 'Cloud monitoring', 'Load balancing']),
        ('Enumerate the special challenges of e-commerce.', ['Sudden Traffic Surges', 'Poor User Experience', 'Lack of Proper Analytics', 'Security']),
        ('Enumerate the classifications of GPU-accelerated ECSs.', ['G series', 'P series']),
        ('Enumerate the items listed under Why BMS?', ['High security', 'High performance', 'Agile deployment', 'Quick integration of cloud services and solutions']),
        ('Enumerate the items listed under the Core Database scenario.', ['High security and performance', 'Quick provisioning', 'Real Application Cluster (RAC)', 'Flexible deployment']),
        ('Enumerate the items listed under High Performance Computing (HPC).', ['High-performance ECS', 'High-performance BMS', 'Excellent network performance']),
        ('Enumerate the five types of networks available for BMS.', ['VPC', 'high-speed network', 'enhanced high-speed network', 'user-defined VLAN', 'InfiniBand network']),
        ('Enumerate the advantages of VPC for BMS.', ['Flexible configuration', 'High security', 'Seamless Interconnection', 'High-speed access']),
        ('Enumerate the items listed under Why IMS?', ['Convenient', 'Flexible', 'Centralized', 'Secure']),
        ('Enumerate the image types.', ['Public image', 'Private image', 'Shared image', 'Marketplace image']),
        ('Enumerate the items listed under Why AS?', ['Automatic resource adjustment', 'Enhanced cost management', 'Improved availability', 'High fault tolerance']),
        ('Enumerate the AS basic concepts.', ['AS group', 'AS configuration', 'AS policy', 'Scaling action', 'Cooldown period', 'Bandwidth scaling']),
    ],
    '6e4a001232': [
        ('Enumerate the advantages of VPC.', ['Flexible configuration', 'Security and reliability', 'Seamless connectivity', 'High-speed access']),
        ('Enumerate what each VPC consists of.', ['private CIDR block', 'route tables', 'subnet']),
        ('Enumerate the advantages of ELB.', ['Robust performance', 'High availability', 'Excellent scalability', 'Ease-of-use']),
        ('Enumerate what ELB consists of.', ['load balancers', 'listeners', 'backend server groups']),
        ('Enumerate the three protocols VPN tunnels support.', ['Point-to-Point Tunneling Protocol (PPTP)', 'Layer 2 Tunneling Protocol (L2TP)', 'Internet Protocol Security (IPsec)']),
        ('Enumerate the VPN advantages.', ['Data security', 'Seamless scale-out', 'Low-cost connection', 'Ease-of-use']),
        ('Enumerate the NAT Gateway advantages.', ['Flexibility', 'Ease of use', 'Cost-effectiveness']),
        ('Enumerate the DNS resolution services.', ['Public domain name resolution', 'Private domain name resolution', 'Reverse resolution', 'Intelligent resolution']),
        ('Enumerate the levels a domain name is divided into.', ['Root domain', 'Top-level domain', 'Second-level domain', 'Third-level domain']),
    ],
    'ad06df44f6': [
        ('Enumerate the advantages of EVS.', ['Various disk types', 'Elastic scalability', 'Real-time monitoring', 'High security and reliability']),
        ('Enumerate the EVS disk types classified by I/O performance.', ['Extreme SSD', 'Ultra-high I/O', 'General Purpose SSD', 'High I/O']),
        ('Enumerate the two EVS device types.', ['Virtual Block Device (VBD)', 'Small Computer System Interface (SCSI)']),
        ('Enumerate the items listed under EVS Encryption.', ['System disk encryption', 'Data disk encryption']),
        ('Enumerate the advantages of OBS.', ['Data durability and service continuity', 'Multi-level protection and authorization management', '100-billion level objects, 10-million level concurrency', 'Easy use and management', 'Tiered storage and on-demand use']),
        ('Enumerate the big data analytics scenarios of OBS.', ['Mass data storage and analysis', 'Query of historical data details', 'Analysis of numerous behavior logs', 'Statistical analysis on public transactions']),
        ('Enumerate what can be used to back up on-premises data to OBS.', ['synchronization clients', 'Cloud Storage Gateway (CSG)', 'DES', 'backup software']),
        ('Enumerate the advantages of SFS.', ['File sharing', 'Elastic scaling', 'Superior performance and reliability', 'Seamless integration', 'Easy operation and low costs']),
    ],
    'cd40bbbbe0': [
        ('Enumerate what ACID stands for.', ['atomicity', 'consistency', 'isolation', 'durability']),
        ('Enumerate the document database deployment modes.', ['Cluster', 'Replica set', 'Single node']),
        ('Enumerate the services Data Encryption Workshop (DEW) consists of.', ['Key Management Service (KMS)', 'Cloud Secret Management Service (CSMS)', 'Key Pair Service (KPS)', 'Dedicated Hardware Security Module (Dedicated HSM)']),
        ('Enumerate the advantages IAM offers.', ['Fine-grained access control for Huawei Cloud resources', 'Cross-account resource access delegation', 'Federated access to Huawei Cloud with existing enterprise accounts']),
    ],
}

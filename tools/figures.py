"""
What each figure in the handouts shows, written out from the page image, so Read handout can show it
in words (the reader has the text only) and every figure question can be answered from what is read.

Each row: (page, caption, description) or (page, caption, description, after). The caption is the
handout's own caption text, or, for a figure the handout does not caption, the name the questions use
for it. The figure is shown right after the block that holds the caption (or the block that starts with
`after`), on that page. The build stops if that block is not found, and checks that every figure
question's answer can be read in a description on the question's page.
"""

FIGURES = {
# ---------------------------------------------------------------- Information Assurance and Security
'6e51b24fe9': [  # Data Privacy
    (1, 'Figure 1. Privacy and Security',
     'Two overlapping circles. The Privacy circle holds: collection of personal information; using and disclosing personal '
     'information in authorised manner; data quality; access to personal information. The Security circle holds: '
     'Confidentiality – data being stored is safe from unauthorised access and use; Integrity – data is reliable and accurate; '
     'Availability – data is available for use when it is needed. Where the two circles overlap: Protection of personal information. '
     'It tells you that privacy and security are different, but both meet in protecting personal information.'),
    (2, 'Figure 1. CIA Triad',
     'A triangle in three parts around "Information Security" in the middle: 1 Confidentiality (top), 2 Integrity (lower left), '
     '3 Availability (lower right). These three together are the CIA triad that guides information security.'),
],
'60156e04c5': [  # Information Privacy Concepts
    (1, 'Figure 1. Information Privacy Development Life Cycle',
     'A cycle of eight boxes. The top row is labelled Privacy by Design: Determine requirements/develop policy → Assess risk → '
     'Select security & privacy controls → Develop program/integration plan. The bottom row is labelled Privacy Engineering: '
     'Implement controls → Perform system integration → Test/evaluate/train → Monitor/audit/incident response, which leads back '
     'up to Determine requirements/develop policy. So privacy by design is the planning half and privacy engineering is the '
     'building and running half of one continuous cycle.'),
    (1, 'Figure 2. Foundational Principles of Privacy by Design',
     'Seven blocks, one per principle: Proactive not Reactive; Preventative not Remedial – Privacy as the Default – Privacy '
     'Embedded into Design – Full Functionality: Positive-Sum, not Zero-Sum – End-to-End Security: Lifecycle Protection – '
     'Visibility and Transparency – Respect for User Privacy.'),
    (3, 'Figure 3. Components of Privacy Engineering',
     'A pentagon made of five puzzle pieces, each with what it produces or uses: Privacy requirements (from laws, regulations, '
     'standards, and best practices); Risk assessment (uses privacy risk models); Privacy engineering and security objectives '
     '(map system capabilities/requirements; assurance that the system meets requirements and addresses risk); Risk management '
     '(select controls, technologies); Privacy impact assessment (risks identified, controls implemented, how the system meets '
     'requirements). A dashed ring around it marks two groups: Privacy impact assessment and Privacy requirements (at the top) '
     'are the privacy-specific components; Risk management, Risk assessment, and Privacy engineering and security objectives '
     'are components used in information security.'),
    (3, 'Figure 4. Risk Management Cycle',
     'Four ovals in a loop: Identify Issues, Assess Risks → Prioritize and Select Controls → Implement Controls → Monitor and '
     'Evaluate → back to Identify Issues, Assess Risks. Prioritize and Select Controls and Implement Controls have arrows both '
     'ways, so you can go back and re-select controls while implementing them.'),
    (4, 'Figure 5. Privacy Engineering Objectives',
     'A triangle of three objectives. Predictability: enabling reliable assumptions by individuals, owners, and operators about '
     'PII and its processing by an information system. Manageability: providing the capability for granular administration of '
     'PII, including alteration, deletion, and selective disclosure. Disassociability: enabling the processing of PII or events '
     'without association to individuals or devices beyond the operational requirements of the system.'),
],
'7fa1feb742': [  # Security Attacks
    (1, 'Figure 1. Security Objectives',
     'A pentagon with "Information and Network Security" in the centre and five objectives on its sides: Confidentiality, '
     'Integrity, Authenticity, Availability, and Accountability. It shows the CIA triad plus two more objectives, authenticity '
     'and accountability.'),
    (2, 'Figure 2. Attacks',
     'Two groups. Passive Attacks: Release of message contents; Traffic analysis. Active Attacks: Replay; Data modification; '
     'Masquerade; Denial of service.'),
    (2, 'Figure 3. Services',
     'Six security services: Authentication, Access control, Data confidentiality, Data integrity, Nonrepudiation, and '
     'Availability service.'),
    (3, 'Figure 4. Types of attacks in the context of a client/server',
     'Five small diagrams of a Client and a Server. (a) Normal flow: client and server talk directly, no attacker. '
     '(b) Passive attack (eavesdrop, traffic analysis): the attacker only listens to the client–server line (dashed arrow down to '
     'the attacker). (c) Active attack (masquerade, data modification): the attacker sits between client and server, and both '
     'talk to the attacker instead of each other. (d) Active attack (masquerade, data modification, denial of service): only the '
     'attacker reaches the server; the client is cut off. (e) Active attack (replay): the attacker listens to the client–server '
     'line, then sends the captured message to the server again.'),
],
'd309977729': [  # Online Privacy
    (1, 'Figure 1. Personal Data Ecosystem',
     'Three rings around a person in the centre. Inner ring, Data Collectors: Financial & Insurance, Retail, Public, Internet, '
     'Medical, Telecommunications & Mobile. Middle ring, Data Brokers: Information Brokers, Catalog Co-ops, Adware & Analytics, '
     'List Brokers, Affiliates, Credit Bureaus, Media Archives, Healthcare Analytics, Websites. Outer ring, Data Users: Government, '
     'Lawyers/Investigators, Individuals, Banks, Employers, Marketers, Media, Law Enforcement, Product/Service Delivery. It shows '
     'personal data moving outward: collected first, then sold or shared by brokers, then used by others.'),
    (2, 'Figure 2. Mobile Ecosystem',
     'A mobile device, drawn in layers from top to bottom: Application, Operating System, Firmware, Hardware. It connects through '
     'Communication networks (Wi-Fi networks and Cellular infrastructure) to the Internet. Linked to the Internet are: Public app '
     'stores (Google, iOS, Amazon, Windows); Device & OS vendor infrastructure (Security updates; Backup & storage; Push '
     'notification services); and Enterprise systems, which hold Enterprise app stores, Access & mobility management (VPN and EMM), '
     'and Backend services (E-mail, File shares, Apps).'),
    (3, 'Figure 3. App Vetting Process',
     'Apps come from the App store and Developer (either one) and go to the Administrator. The Administrator sends the app to App '
     'testing, where three kinds of analyzers (Services, Tools, Humans) produce reports/risk assessments. These go to App '
     'approval/rejection, which has two roles, Auditor and Approver: the Auditor gives a Recommendation to the Approver, and the '
     'Approver sends the approval/rejection back to the Administrator. '
     'The Administrator then gives the Approved app to the User.'),
],
'3077684dde': [  # Risk Assessment and Privacy Awareness
    (1, 'Figure 1. Method for Determining Information Security Risk',
     'Four questions at the top: Asset – What are you trying to protect? Threat – What could happen to cause harm? '
     'Vulnerability – How could a threat action occur? Controls – What is currently reducing the risk? Arrows lead down: '
     'Asset —Value→ Impact; Threat —Severity→ Impact; Threat —Strength/frequency→ Likelihood; Vulnerability —Extent→ Likelihood; '
     'Controls —Effectiveness→ Likelihood. Impact asks "What is the impact to business?" and Likelihood asks "How likely is the '
     'threat action given the controls?". Then Impact —Loss magnitude→ Level of Risk, and Likelihood —Loss event frequency→ '
     'Level of Risk. So risk comes from how much is lost (impact) and how often it happens (likelihood).'),
    (2, 'Figure 2. Cybersecurity Learning Continuum',
     'Four levels stacked from the bottom up, each with who it is for and what it covers. AWARENESS – All employees – Acceptable '
     'and unacceptable behavior. CYBERSECURITY ESSENTIALS – All users involved with IT systems – Security basics and literacy, '
     'secure IT use. ROLE-BASED TRAINING – Functional roles relative to IT systems – Manage, acquire, design and develop, '
     'implement and operate, review and evaluate. EDUCATION/CERTIFICATION – IT security specialists – Risk management, security '
     'management. A brace marks Cybersecurity Essentials and Role-Based Training together as "Training".'),
],
'0948bfd294': [  # Philippine Data Privacy Law
    (2, 'Figure 1. Data Controller and Data Processor',
     'Three parts joined by arrows: DATA SUBJECT → DATA CONTROLLER → DATA PROCESSOR. Data Subject: any natural person whose '
     'personal data is collected, retained or processed. Data Controller: responsible for the data in their possession, such as '
     'personal data of employees, prospects/leads, customers or suppliers, among others. Data Processor: that service provider '
     'who must access personal data that are the responsibility of the Data Controller.'),
],
# ---------------------------------------------------------------- IT Service Management
'229cfcc1d3': [  # IT Service Methods
    (1, 'Figure 1. Retrieved from Bordoloi',
     'Two arrows across the page. The top arrow is the Physical Value Chain: Production → Distribution → Retailing → Customer. '
     'Each physical activity points down to the bottom arrow, the Virtual Value Chain: New Processes (Stage 1), New Knowledge '
     '(Stage 2), New Products (Stage 3), New Relationships (Stage 4). A box explains the link: apply the generic value-adding '
     'steps of the information world – Gather, Organize, Select, Synthesize, Distribute – to each physical activity to create '
     'virtual value.'),
],
'd02ec6779c': [  # IT Service Systems for Enterprises
    (6, 'DevOps tools periodic table',
     'Figure 1, the DevOps tools periodic table (The Periodic Table of DevOps Tools, V4, by digital.ai). Like the chemistry '
     'periodic table, each square is one tool with a short symbol, for example Gi for Git, Gh for GitHub, Jn for Jenkins, Dk for '
     'Docker, Ku for Kubernetes, Aws for AWS, Az for Azure, Sl for Slack, Jm for JMeter. Colours group the tools by what they do: '
     'AIOps/Analytics, Artifact/Package Management, Cloud, Collaboration, Configuration Automation, Containers, Continuous '
     'Integration, Database Management, Deployment, Enterprise Agile Planning, Issue Tracking/ITSM, Release Management, Security, '
     'Serverless/PaaS, Source Control Management, Testing, and Value Stream Management. The small code in each square’s corner '
     'is its license: Os = Open Source, Fr = Free, Fm = Freemium, Pd = Paid, En = Enterprise. It tells you which tools exist for '
     'each part of the DevOps pipeline, so a team can pick the right tool for each function.',
     'Technology – often regarded as the most important'),
],
'0f4c88662f': [  # IT Service System Design
    (1, 'Figure 1. Customer-experience service system design',
     'Five numbered boxes. (1) Initial Customer Expectations lead up to (2) Company Develops & Communicates Value Proposition. '
     '(2) is linked both ways with (3) Company Designs Customer-Experience System. (2) also shapes (4) Shaped Customer '
     'Expectations. Both (3) and (4) lead into the diamond (5) Actual Customer Experience – the 1st/2nd Moment of Truth. From (5), '
     'a dashed line loops back to (4): the actual experience in turn shapes what the customer expects next time.'),
],
# ---------------------------------------------------------------- Network Technology 2
'beba83bccf': [  # Cloud Computing Basics
    (1, 'Enterprises Are Migrating to the Cloud Architecture',
     'The figure shows three steps from left to right. Conventional IT architecture: App 1 on its own OS on its own physical '
     'server, and App 2 on its own OS on another server. Virtualized architecture: App 1/OS and App 2/OS both run on a '
     'Virtualization layer, as VMs sharing hardware. Cloud architecture: App 1/OS and App 2/OS run on a Cloud OS that pools many '
     'servers and storage. So the layer under the OSs changes from separate hardware, to Virtualization, to Cloud OS.'),
    (4, 'Service Model for Cloud Computing',
     'The figure shows four stacks of the same nine layers, top to bottom: Application, Data, Runtime environment, Middleware, OS, '
     'Virtualization, Server, Storage, Network. Traditional IT: every layer, from Application to Network, is user-side '
     'management. IaaS: Application, Data, Runtime environment, Middleware, and OS are user-side management; Virtualization, '
     'Server, Storage, and Network are cloud platform management. PaaS: only Application and Data are user-side management; the '
     'rest are cloud platform management. SaaS: none – all layers are cloud platform management. The further right, the less the '
     'user manages.'),
],
'9e38bb3330': [  # Cloud Computing Technologies
    (1, 'Overview figure',
     'Three groups of cloud services. Compute: Virtualization and Container. Network: Classic network and Virtual network. '
     'Storage: Block storage, File storage, and Object storage.',
     'Cloud Computing Technologies'),
    (2, 'Virtualization concepts figure',
     'Two stacks side by side. A physical server: Applications on a Host OS on the Host machine. A guest machine (VM): '
     'Applications on a Guest OS, on a Hypervisor, on the Host machine. So in virtualization the Hypervisor sits between the '
     'Guest OS and the Host machine, while without it the Host OS sits between the Applications and the Host machine.',
     'Important Virtualization Concepts'),
    (2, 'Computing resources figure',
     'Three overlapping circles – Memory, GPU, and CPU – with pictures of memory sticks, an NVIDIA GPU card, and x86 and Kirin '
     'processor chips. These are the computing resources a cloud provides and combines.',
     'Computing Resources Around Us'),
    (3, 'Container timeline figure',
     'A timeline of container technology: 1979 Unix Chroot; 2000 FreeBSD Jails; 2001 Linux Vserver; 2004 Solaris Containers; '
     '2005 OpenVZ; 2006 Process Containers; 2007 Cgroups; 2008 LXC; 2011 Warden; 2013 Docker; 2014 Rocket; 2016 Windows Containers.',
     'Container Technology Development'),
    (4, 'Containerized applications figure',
     'Containerized Applications: Applications A to F sit on Containers, the Containers sit directly on the Host OS, and the '
     'Host OS sits on the Infrastructure. There is no guest OS per application – containers share the host’s OS.',
     'Difference Between Containers and VMs'),
    (5, 'VM figure',
     'Three VMs, each with its own Application (A, B, C) and its own Guest OS. All the VMs sit on the Hypervisor, which sits on '
     'the Infrastructure. Compared with containers, each VM carries a full guest OS.',
     'Difference Between Containers and VMs'),
    (6, 'Container services figure',
     'HUAWEI CLOUD in the middle, linked to its three container services: Cloud Container Engine (CCE); Cloud Container Instance '
     '(CCI); and Software Repository for Container (SWR), which provides images for container instances.',
     'HUAWEI CLOUD Container Services'),
    (7, 'Virtual network figure',
     'A host machine running three guest machines, each with Application A, Bins/Libs, and a Guest OS, and each with virtual '
     'NICs. The first guest machine reaches the host’s physical NICs through a Bridge and through NAT; the other two connect '
     'through a Virtual switch, which links them to the physical NICs.',
     'Basic Concepts of Virtual Networks'),
    (8, 'Bridge and NAT figure',
     'Two host machines. Bridge (left): a bridge Br joins the VMs’ TAP 0, TAP 1, and TAP 2 interfaces to the physical network port, '
     'so the VMs sit on the same network as the host. NAT (right): the TAP interfaces connect through a NAT device instead, so the '
     'VMs share the host’s address and are hidden behind it.',
     'NAT forwards the traffic to external networks'),
    (8, 'OVS/EVS figure (page 8)',
     'VM 1 to VM 6, each running EulerOS, sit on the FusionCompute platform across Server A and Server B. Under FusionCompute '
     'are two virtual switches that span both servers: Virtual Switch 1 (Web) and Virtual Switch 2 (App). Each VM connects to '
     'one of them, and the virtual switches connect to the servers’ physical NICs.',
     'Enhanced vSwitch (EVS)'),
    (10, 'Object storage figure (page 10)',
     'Clients reach the object storage servers through a LAN. One server runs the object storage management software; the others '
     '(Server 1 to Server N) run object storage software, keep objects in a storage pool, and store them on SSDs.',
     'Object Storage'),
    (10, 'Enterprise Storage figure',
     'Three set-ups. Disks in a server: the server’s CPU and RAM use its own disks. External disk array (DAS): the server’s '
     'disks connect through a SCSI card (with RAID) to a JBOD (Just a Bunch Of Disk). Storage area network (SAN/NAS): in SAN, app '
     'servers with their own file systems connect through a SAN to RAID storage; in NAS, multiple app servers connect through a '
     'LAN to storage that holds the file system and RAID.',
     'Enterprise Storage'),
    (11, 'HUAWEI CLOUD storage figure',
     'HUAWEI CLOUD and its three storage services: Elastic Volume Service (EVS) – provides block storage for ECSs; Scalable File '
     'Service (SFS) – stores shared files for ECSs; Object Storage Service (OBS) – stores unstructured data.',
     'HUAWEI CLOUD Storage Services'),
],
'31d4655710': [  # Compute Cloud Services
    (2, 'ECS Architecture figure',
     'The administrator manages ECSs through the Management Console and APIs. Inside a Region, a VPC spans AZ 1 and AZ 2. In each '
     'AZ, a Security Group gives the ECS secure isolation; the ECS sits in a Subnet, stores data on an EVS disk, and has a NIC that '
     'connects to an EIP for Internet traffic and to a private IP address for intranet traffic. Around it: IMS provides images '
     'for creating ECSs; Key pair and Password authenticate logins for Linux or Windows; OBS and CBR back up the EVS disks; IAM '
     'authenticates your account; Cloud Eye monitors resources; CTS records ECS operations.',
     'ECS Architecture'),
    (5, 'BMS Architecture figure',
     'The same layout as the ECS architecture, with a BMS in place of the ECS. The administrator uses the Management Console and '
     'API. In each AZ of the VPC, a Security Group isolates the BMS, which sits in a Subnet with an EVS disk and a NIC (EIP for '
     'Internet, private IP address for intranet). IMS provides images for creating BMSs; Key pair and Password authenticate '
     'logins; OBS and CBR handle backup; IAM authenticates your account; Cloud Eye monitors resources; CTS records BMS operations.',
     'BMS Architecture'),
    (7, 'BMS Lifecycle Management figure',
     'A cycle of BMS operations: Create → Search → Start → Log in → Restart → Stop → Delete, and back to Create.',
     'BMS Lifecycle Management'),
],
'6e4a001232': [  # Network Cloud Services
    (1, 'VPC Architecture figure',
     'Two VPCs. VPC 1 connects to the on-premises data center through a VPN, and to the Internet through an Internet gateway '
     'with an EIP. VPC 2 connects to the on-premises data center through Direct Connect, and to the Internet through an Internet '
     'gateway and a NAT Gateway. VPC 1 and VPC 2 are joined by VPC Peering. Inside each VPC, a Router links Subnet 1 and Subnet 2 '
     '(and an L2CG); a Network ACL sits in front of each subnet, and each subnet’s servers are in a security group (Security '
     'groups 1 to 4).',
     'VPC Architecture'),
    (4, 'ELB Architecture figure',
     'A Load balancer with three Listeners. Each listener has a Forwarding policy plus its protocol and port: Protocol HTTPS, '
     'Port 443; Protocol HTTP, Port 81; Protocol TCP, Port 80. Each listener sends traffic to a Backend server group of backend '
     'servers. Each backend server group has a Health check plus a matching protocol and port (HTTPS 443, HTTP 81, TCP 80).',
     'ELB Architecture'),
    (7, 'Public NAT Gateway figure',
     'Servers in Subnets 1 to 4, across AZ 1 and AZ 2 of a VPC, reach the Internet through one NAT gateway, and the NAT gateway '
     'goes out through an EIP that sits between it and the Internet.',
     'NAT Gateway Architecture (Public NAT Gateway)'),
    (7, 'Private NAT Gateway figure',
     'A remote private network (a data center and a VPC) connects to a Transit VPC: the data center through Direct Connect/VPN, '
     'and the VPC through VPC Peering. The Transit VPC has a Transit subnet that holds the IP address pool. A Private NAT gateway '
     'does SNAT/DNAT between the Transit VPC and Local VPC 1 (192.168.0.0/24), whose servers are in Subnet 1 and Subnet 2.',
     'NAT Gateway Architecture (Private NAT Gateway)'),
],
'ad06df44f6': [  # Storage Cloud Services
    (1, 'EVS Architecture figure',
     'EVS disks are attached to servers – ECSs and BMSs. From the EVS disks you can create backups (EVS disk backups) and create '
     'snapshots (EVS snapshots); from backups and snapshots you can go back the other way to create new disks and restore data.',
     'EVS Architecture'),
    (2, 'Shared EVS disk figure',
     'One shared disk attached to four ECSs at the same time. The ECSs that share the disk are managed by a Cluster management '
     'system.',
     'Shared EVS Disks'),
    (3, 'EVS Snapshot figure',
     'Five steps showing a disk’s data index and data space. (1) Disk v1 is created with no data (all zeros). (2) Data d1 and d2 '
     'are written to v1. (3) Snapshot s1 is created; it points to the same d1 and d2 – no data is copied. (4) New data d3 and d4 is '
     'written to v1; s1 still points only to d1 and d2. (5) Snapshot s2 is created and points to d1, d2, d3, and d4. A snapshot '
     'only records which data blocks existed at that moment.',
     'EVS Snapshot'),
    (4, 'Three-Copy Redundancy figure',
     'Server A, Server B, and Server C, each with a physical disk. Every data block is stored three times, on different servers: '
     'P1, P1′, and P1″, and so on. Physical disk A of Server A holds P1, P2′, P3″, P4′, P5, P6′. Physical disk B of Server B '
     'holds P6″, P4, P2, P3, P5′, P1″. Physical disk C of Server C holds P3′, P5″, P1′, P2″, P4″, P6. If one server fails, '
     'the other two copies are still there.',
     'EVS Three-Copy Redundancy'),
    (5, 'Data Rebuild flowchart',
     'Start → Data copies are scattered in the storage system. → A physical device fails. → The system automatically identifies '
     'the failure cause. → Data copies are automatically rebuilt and concurrently restored on multiple nodes. → End.',
     'Data Rebuild'),
    (7, 'OBS Architecture figure',
     'The Console, SDKs, APIs, and tools reach the buckets through the REST API. Each Bucket holds Objects, and each Object is '
     'made of three parts: Key, Data, Metadata.',
     'Data that refers to the content of an object.'),
],
'cd40bbbbe0': [  # Database, Security, and CDN Services
    (3, 'HSS figure',
     'The Security console sends two things to the HSS cloud protection center: Deliver configurations, Deliver scan tasks. The protection '
     'center uses technologies such as AI, machine learning, and deep algorithms to analyze security risks in servers, and '
     'integrates antivirus engines to detect and kill malicious programs in servers. An Agent runs on each protected server – '
     'HUAWEI CLOUD Linux server, HUAWEI CLOUD Windows server, Third-party cloud server, Offline server – and the agents report '
     'server security information back to the protection center.',
     'Security Services'),
    (4, 'WAF figure',
     'Traffic comes from the Internet/VPN/DC into HUAWEI CLOUD through a load balancer. Inside the VPC it passes through the '
     'Dedicated WAF instances, then an (Optional) Internal load balancer, and finally reaches the Web applications and websites '
     'that WAF protects.',
     'Security services are developed'),
],
# ---------------------------------------------------------------- Computer Graphics Programming
'73c7841a3a': [  # Introduction to Computer Graphics
    (2, 'Figure 1. Examples of wireframe meshes',
     'A sphere and a teapot drawn only as wireframes: the lines of the triangles (the mesh) that make up each 3D shape, with no '
     'colour or surface.'),
    (2, 'Figure 2. Renderings of a sphere',
     'The same sphere rendered four ways: as a wireframe of its triangles; with each triangle filled with colours blended from '
     'its vertices; with an image (a grid) applied as a texture; and smoothly shaded blue with a light highlight. It shows how '
     'the same geometry looks different depending on how it is rendered.'),
    (3, 'Figure 3. One scene rendered from multiple camera locations and angles',
     'The same scene – a coloured cube and a sphere on a coloured grid floor – shown three times from different camera positions '
     'and angles. The objects do not change; only the point of view does.'),
    (3, 'Figure 4. An image file used as a texture for a 3D object',
     'Left: a cross-shaped image of sky and grass (the six faces of a cube laid out flat). Right: the cube with that image wrapped '
     'onto its faces, sky on top and grass below.'),
],
'0b7cd490c2': [  # Vectors and Matrices
    (1, 'Figure 1. A collection of vectors',
     'Three vectors on a grid. Red v starts at the origin (0, 0) and ends at (3, 2); it is labelled (3, 2). Blue w starts at '
     '(1, 3) and ends at (4, 5); it is also labelled (3, 2). Green n points left from (6, 3) to (3, 3) and is labelled (-3,0). '
     'v and w have the same components, (3, 2), at different locations – a vector is a displacement, not a position.'),
    (1, 'Figure 2. Vector addition',
     'v = <2,5> drawn from a starting point; w = <4,-2> drawn from the head of v; u = v+w = <6,3> drawn from the start of v to '
     'the head of w. The sum shares the initial point of v and the terminal point of w.'),
    (2, 'Figure 3. Sample graph showing a vector’s length',
     'Vector v from the origin to (4, 2). Its two sides are x = 4 and y = 2: the horizontal side is marked x = 4 and the '
     'vertical side y = 2, making a right triangle, so its length is the square root of 4² + 2² = √20 ≈ 4.47.'),
    (2, 'Figure 4. A 4x4 matrix',
     'Four rows of elements: A00 A01 A02 A03 / A10 A11 A12 A13 / A20 A21 A22 A23 / A30 A31 A32 A33. The first subscript is the row, '
     'the second is the column, both starting at 0.'),
    (2, 'Figure 5. A 4x4 identity matrix',
     'Rows: 1 0 0 0 / 0 1 0 0 / 0 0 1 0 / 0 0 0 1 – ones along the diagonal, zeros everywhere else.'),
    (2, 'Figure 6. A transpose of a 4x4 matrix',
     'The matrix with rows A00 A01 A02 A03 / A10 A11 A12 A13 / A20 A21 A22 A23 / A30 A31 A32 A33 equals, when transposed, the matrix '
     'with rows A00 A10 A20 A30 / A01 A11 A21 A31 / A02 A12 A22 A32 / A03 A13 A23 A33: rows become columns.'),
],
'5f40850550': [  # Geometric Transformation
    (4, 'Figure 1. The frustum for a perspective transformation',
     'x, y, and z axes, and in front of the origin a frustum: a box-like shape whose small rectangle (the near side, nearest the '
     'origin) widens out to a large rectangle (the far side). A red line runs from a point inside the frustum back to the origin.'),
    (5, 'Figure 2. The effect of the angle of view on the size of a frustum',
     'Two side views (y and z axes) of a frustum between a near plane and a far plane. On the left the angle of view is small, so '
     'the frustum is narrow; on the right the angle is larger, so the frustum is much wider at the far plane. A larger angle of '
     'view means a bigger visible region.'),
    (5, 'Figure 3. The aspect ratio r = w/h of the frustum',
     'The frustum seen from the front, along the negative z-axis: a rectangle centred on the x and y axes, with its width marked '
     'w and its height marked h. The aspect ratio is r = w/h.'),
    (5, 'Figure 4. Projecting points from the frustum to the projection window',
     'Three coloured points inside the frustum, each with a dotted line drawn back to the origin. Where each line crosses the '
     'small near rectangle (the projection window) is where that point appears on screen.'),
],
'bfa3cb7c85': [  # A Scene Graph Framework
    (1, 'Figure 1. A tree with seven nodes',
     'Root node A at the top, with child nodes B, C, and D. B has child nodes E and F; D has child node G; C has none.'),
    (1, 'Figure 2. A scene and its scene graph',
     'At the top, the finished scene: ground, a sun, three windmills, and a red cart on a road. Below it, the scene graph. The '
     'basic objects at the bottom are GROUND, CIRCLE, FILLED CIRCLE, LINE, FILLED SQUARE, and VANE. Built from them are SUN (a '
     'circle, a filled circle, and 12 lines), WHEEL (a filled circle twice and 12 lines), WINDMILL (one filled square and three '
     'vanes), and CART (two wheels and two filled squares). The scene itself uses the ground, the sun, the cart, and the windmill '
     'three times. Each arrow is one use of the lower object in the higher one.'),
    (2, 'Figure 3. A table consisting of five boxes',
     'A brown table: one large flat box for the top and four narrow, tall boxes for the legs – five boxes grouped as one object.'),
    (2, 'Figure 4. A scene containing multiple geometric shapes',
     'A grid floor with red, green, and blue axis lines, and several textured shapes placed around it: a cone, a short box, a '
     'sphere, a cylinder, and a flat square.'),
],
'aef0b80e76': [  # Textures, Lighting, and Shadows
    (1, 'Figure 1. A brick wall texture',
     'A triangle covered with a brick wall image – an image (texture) applied to the surface of a shape.'),
    (1, 'Figure 2. Mapped texture coordinates',
     'The brick triangle on a grid with texture coordinates at the corners: (0, 1) upper left, (0.5, 1) top centre, (1, 1) upper '
     'right, (0, 0) lower left, (1, 0) lower right. The triangle’s top vertex takes (0.5, 1) and its bottom corners take (0, 0) and '
     '(1, 0).'),
    (1, 'Figure 3. Example of a mipmap',
     'The same brick texture repeated at smaller and smaller sizes – each one half the size of the one before – used for '
     'surfaces that are farther away.'),
    (2, 'Figure 4. Types of lighting',
     'The same cube lit four ways: ambient (dim, flat light everywhere), diffuse (the faces facing the light are brighter), '
     'specular (only a shiny highlight), and combined (Phong) – ambient, diffuse, and specular together.'),
    (2, 'Figure 5. A scene with and without shadows',
     'The same room with three boxes on a wooden floor, shown WITHOUT SHADOWS and WITH SHADOWS. With shadows it is much clearer '
     'where each box sits and how high it is.'),
],
# ---------------------------------------------------------------- Game Development
'6d0e9cafd6': [  # Player Elements
    (2, 'Figure 1. MBTI diagram',
     'Four rows, each a pair of opposite preferences. Source of energy: E Extroverted (others) ↔ (self) Introverted I. Source of '
     'information: S Sensing (data) ↔ (ideas) Intuitive N. Approach to solving problems: T Thinking (objective) ↔ (subjective) '
     'Feeling F. Orientation to outside world: J Judging (organized) ↔ (flexible) Perceiving P.',
     'Myers-Briggs Type Indicator (MBTI): In 1943'),
],
'2cd0d6e06f': [  # Story and Character Development
    (1, 'Figure 1. Three-act story structure',
     'Three boxes joined by arrows. Beginning, act 1: Capture Attention, Introduce Problem. Middle, act 2: Provide Tension, '
     'Present Obstacles. End, act 3: Provide Closure, Resolve Problem.'),
],
}

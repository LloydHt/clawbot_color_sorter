# Clawbot Color Sorter

Simulation ROS2 d'un robot VEX V5 Clawbot capable de détecter des cubes colorés et de les déposer sur une cible de la même couleur, de manière autonome. Le projet est entièrement simulé (Gazebo Harmonic), sans matériel requis.

## Objectif du projet

Ce projet a deux buts :

1. Apprendre et mettre en pratique les concepts de robotique mobile et de manipulation avec ROS2 : modélisation URDF/Xacro, simulation physique, perception par vision, machines à états, contrôle moteur.
2. Construire un portfolio technique démontrant une maîtrise de la stack ROS2/Gazebo/C++ standard de l'industrie.

Le robot simulé reproduit la cinématique du VEX V5 Clawbot (base à 4 roues, bras à 2 segments, pince à 2 doigts), avec des géométries simplifiées plutôt qu'un modèle CAD fidèle, afin de se concentrer sur les algorithmes plutôt que sur la fidélité visuelle.

## Aperçu du fonctionnement

Le robot évolue dans un environnement contenant trois cubes de couleurs différentes (rouge, bleu, jaune) et trois cibles fixes correspondant à chaque couleur. Le comportement attendu est le suivant :

1. Le robot recherche un cube dans son champ de vision.
2. Il s'approche du cube détecté et referme sa pince dessus.
3. Il identifie la cible correspondant à la couleur du cube en main.
4. Il se déplace jusqu'à cette cible et y dépose le cube.
5. Le cycle recommence jusqu'à ce que tous les cubes soient triés.

## Architecture du projet

Le projet est organisé en plusieurs packages ROS2, chacun avec une responsabilité claire :

| Package | Rôle |
|---|---|
| `clawbot_description` | Modèle URDF/Xacro du robot (châssis, roues, bras, pince, caméra) |
| `clawbot_gazebo` | Monde de simulation Gazebo (sol, cubes colorés, cibles) |
| `clawbot_perception` | Détection des cubes et cibles par couleur à partir du flux caméra |
| `clawbot_behavior` | Machine à états gérant la logique de tri autonome |
| `clawbot_control` | Contrôle du bras, de la pince et de la base du robot |
| `clawbot_bringup` | Orchestration globale : launch files regroupant l'ensemble du système |

### Stack technique

- ROS2 Jazzy Jalisco
- Gazebo Harmonic (via `ros_gz`)
- C++ pour l'ensemble des nodes
- OpenCV pour le traitement d'image
- URDF/Xacro pour la description du robot

## Prérequis

- Ubuntu 24.04
- ROS2 Jazzy installé (voir la documentation officielle ROS2)
- Gazebo Harmonic et le pont `ros_gz`

```bash
sudo apt update
sudo apt install ros-jazzy-desktop ros-jazzy-ros-gz ros-jazzy-xacro \
    ros-jazzy-robot-state-publisher ros-jazzy-joint-state-publisher-gui \
    ros-jazzy-rviz2 ros-jazzy-teleop-twist-keyboard ros-jazzy-rqt-image-view
```

## Installation

```bash
mkdir -p ~/clawbot_ws/src
cd ~/clawbot_ws/src
git clone https://github.com/<ton-username>/clawbot_color_sorter.git
cd ~/clawbot_ws
colcon build --symlink-install
source install/setup.bash
```

## Utilisation

### Visualiser le modèle du robot seul (RViz2)

```bash
ros2 launch clawbot_description display.launch.py
```

### Lancer la simulation complète (Gazebo)

```bash
ros2 launch clawbot_gazebo world.launch.py
```

### Contrôler le robot manuellement (téléopération)

Dans un autre terminal, une fois la simulation lancée :

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

### Lancer le comportement autonome de tri

```bash
ros2 launch clawbot_bringup autonomous_sort.launch.py
```

## Modélisation du robot

Le robot reproduit la cinématique du VEX V5 Clawbot avec des dimensions approximatives basées sur les spécifications officielles VEX (roues de 4 pouces / 101.6 mm, bras articulé à quatre barres) :

- Châssis : 35 x 35 x 5 cm
- 4 roues motrices, diamètre 10.16 cm
- Bras à 2 segments (épaule + coude), 15 cm chacun
- Pince à 2 doigts

Les géométries utilisées sont des primitives simples (boîtes, cylindres) plutôt qu'un import CAD fidèle. Ce choix permet de conserver une cinématique correcte tout en évitant les questions de licence liées à la redistribution du CAD VEX officiel, et en réduisant considérablement le temps de mise en place du modèle.

## État d'avancement

- [x] Modèle URDF/Xacro du robot
- [x] Monde Gazebo avec cubes colorés et cibles
- [x] Base mobile fonctionnelle (contrôle différentiel)
- [x] Caméra simulée fonctionnelle
- [ ] Détection de couleur (perception)
- [ ] Machine à états du comportement autonome
- [ ] Contrôle du bras et de la pince
- [ ] Tri complet multi-couleurs validé

## Origine et inspiration

Ce projet s'inspire d'un article de blog MathWorks décrivant la construction d'un environnement virtuel Simscape pour le VEX V5 Clawbot :

- Creating Virtual Robot Environments in Simscape (MathWorks Student Lounge, 2020)

L'approche a été portée vers ROS2 et Gazebo pour obtenir un projet entièrement open-source, sans dépendance à une licence logicielle propriétaire.

## Licence

Ce projet est distribué sous licence MIT. Voir le fichier LICENSE pour plus de détails.
cmake_minimum_required(VERSION 3.8)
project(clawbot_description)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# Installe les dossiers de ressources (URDF/Xacro, launch files, config RViz)
# dans le share directory du package, pour que ros2 launch / xacro
# puissent les retrouver via get_package_share_directory().
install(
  DIRECTORY urdf launch rviz
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
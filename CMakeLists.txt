cmake_minimum_required(VERSION 3.22)
project(youbot_description NONE)

find_package(ament_cmake REQUIRED)

install(DIRECTORY controller meshes robots urdf
  DESTINATION share/${PROJECT_NAME})

if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)

  ament_add_pytest_test(robot_descriptions_urdf test/test_robot_description.py)
  set_tests_properties(robot_descriptions_urdf PROPERTIES
    ENVIRONMENT_MODIFICATION "AMENT_PREFIX_PATH=path_list_prepend:${CMAKE_INSTALL_PREFIX}")
endif()

ament_package()


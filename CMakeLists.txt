cmake_minimum_required(VERSION 3.8)
project(rsf_debugger)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic -O2)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(jsk_rviz_plugins REQUIRED)
find_package(std_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(diagnostic_msgs REQUIRED)
find_package(nmea_msgs REQUIRED)
find_package(nav_msgs REQUIRED)

add_executable(rsf_state_debugger src/rsf_state_debugger.cpp)
target_compile_features(rsf_state_debugger PUBLIC cxx_std_17)

ament_target_dependencies(rsf_state_debugger
  "rclcpp"
  "jsk_rviz_plugins"
  "std_msgs"
  "sensor_msgs"
  "diagnostic_msgs"
  "nmea_msgs"
  "nav_msgs"
)

install(TARGETS
  rsf_state_debugger
  DESTINATION lib/${PROJECT_NAME}
)

# Python スクリプトのインストール
install(PROGRAMS
  scripts/audio_warning_player.py
  DESTINATION lib/${PROJECT_NAME}
)

install(
  DIRECTORY config sounds
  DESTINATION share/${PROJECT_NAME}/
)

ament_export_dependencies(
  rclcpp
  jsk_rviz_plugins
  std_msgs
  sensor_msgs
  diagnostic_msgs
  nmea_msgs
  nav_msgs
)

ament_package()

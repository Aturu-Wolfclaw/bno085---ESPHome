# ESPHome BNO085 External Component

This component adds BNO085 IMU support to ESPHome as an external component.

## Status

- Supported transport: I2C
- Native SH2 driver (no Arduino runtime dependency)
- Works with ESP-IDF (ESP32)
- Default address: `0x4A` (some boards use `0x4B`)

## Import from GitHub

```yaml
external_components:
  - source:
      type: git
      url: https://github.com/timmchugh11/bno085---ESPHome
      ref: main
    components: [ bno085 ]
```

For stable builds, pin `ref` to a commit SHA instead of `main`.

## Basic YAML

```yaml
i2c:
  sda: 8
  scl: 9
  scan: true

bno085:
  id: imu
  address: 0x4A
  update_interval: 1s
  rotation_vector_interval: 1s
  linear_acceleration_interval: 1s
  gyroscope_interval: 1s

  roll:
    name: "BNO085 Roll"
  pitch:
    name: "BNO085 Pitch"
  yaw:
    name: "BNO085 Yaw"

  quaternion_w:
    name: "BNO085 Quaternion W"
  quaternion_x:
    name: "BNO085 Quaternion X"
  quaternion_y:
    name: "BNO085 Quaternion Y"
  quaternion_z:
    name: "BNO085 Quaternion Z"

  accuracy:
    name: "BNO085 Rotation Vector Accuracy"
  calibration_status:
    name: "BNO085 Rotation Vector Calibration Status"

  linear_accel_x:
    name: "BNO085 Linear Accel X"
  linear_accel_y:
    name: "BNO085 Linear Accel Y"
  linear_accel_z:
    name: "BNO085 Linear Accel Z"

  gyro_x:
    name: "BNO085 Gyro X"
  gyro_y:
    name: "BNO085 Gyro Y"
  gyro_z:
    name: "BNO085 Gyro Z"
```

## Full Sensor Options

- `roll`, `pitch`, `yaw`
- `quaternion_w`, `quaternion_x`, `quaternion_y`, `quaternion_z`
- `accuracy` (rotation vector estimated accuracy, radians)
- `calibration_status` (rotation vector report status, 0-3)
- `linear_accel_x`, `linear_accel_y`, `linear_accel_z` (acceleration without gravity, m/s²)
- `gyro_x`, `gyro_y`, `gyro_z`

All sensors are optional. Quaternion values are unitless and come from the same
rotation vector as roll, pitch, and yaw: `w` is the real part; `x`, `y`, and `z`
are the imaginary parts. Linear acceleration uses the sensor's axes, is estimated
by the BNO085, and may contain residual error.

`accuracy` is the rotation vector's estimated heading accuracy, not a guarantee
of actual error. `calibration_status` is the rotation vector report's accuracy
level: 0 unreliable, 1 low, 2 medium, and 3 high. It does not indicate whether
trackers have been aligned to each other or calibrated for a pose. Both are
updated with the rotation vector and can be configured independently.

Existing configurations must remove `accel_x`, `accel_y`, `accel_z`, and
`accelerometer_interval`; these options are no longer supported. Use the
`linear_accel_*` sensors for acceleration with gravity removed.

Optional timing settings:

- `rotation_vector_interval` (default `100ms`; applies to angles, quaternion, accuracy, and status)
- `linear_acceleration_interval` (default `100ms`)
- `gyroscope_interval` (default `100ms`)

The component's `update_interval` also defaults to `100ms`. Explicit settings
in the YAML override these defaults.

## Address Detection

Enable `i2c.scan: true` and check logs at boot.

Expected BNO08x addresses are usually:

- `0x4A`
- `0x4B`

If neither appears in the scan, check wiring, pull-ups, power, and ground.

## Notes

- Component implementation uses vendored Hillcrest SH2 sources in this repository.
- No PlatformIO Adafruit library install is required for this component.

import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import i2c, sensor
from esphome.const import (
    CONF_ID,
    STATE_CLASS_MEASUREMENT,
    UNIT_DEGREES,
    UNIT_METER_PER_SECOND_SQUARED,
)

CODEOWNERS = ["@timmchugh11"]
DEPENDENCIES = ["i2c"]
AUTO_LOAD = ["sensor"]

bno085_ns = cg.esphome_ns.namespace("bno085")
BNO085Component = bno085_ns.class_(
    "BNO085Component", cg.PollingComponent, i2c.I2CDevice
)

CONF_ROLL = "roll"
CONF_PITCH = "pitch"
CONF_YAW = "yaw"
CONF_QUATERNION_W = "quaternion_w"
CONF_QUATERNION_X = "quaternion_x"
CONF_QUATERNION_Y = "quaternion_y"
CONF_QUATERNION_Z = "quaternion_z"
CONF_ACCURACY = "accuracy"
CONF_CALIBRATION_STATUS = "calibration_status"
CONF_LINEAR_ACCEL_X = "linear_accel_x"
CONF_LINEAR_ACCEL_Y = "linear_accel_y"
CONF_LINEAR_ACCEL_Z = "linear_accel_z"
CONF_GYRO_X = "gyro_x"
CONF_GYRO_Y = "gyro_y"
CONF_GYRO_Z = "gyro_z"
CONF_ROTATION_VECTOR_INTERVAL = "rotation_vector_interval"
CONF_LINEAR_ACCELERATION_INTERVAL = "linear_acceleration_interval"
CONF_GYROSCOPE_INTERVAL = "gyroscope_interval"

ANGLE_SENSOR_SCHEMA = sensor.sensor_schema(
    unit_of_measurement=UNIT_DEGREES,
    accuracy_decimals=2,
    state_class=STATE_CLASS_MEASUREMENT,
)

QUATERNION_SENSOR_SCHEMA = sensor.sensor_schema(
    accuracy_decimals=4,
    state_class=STATE_CLASS_MEASUREMENT,
)

ACCURACY_SENSOR_SCHEMA = sensor.sensor_schema(
    unit_of_measurement="rad",
    accuracy_decimals=4,
    state_class=STATE_CLASS_MEASUREMENT,
)

CALIBRATION_STATUS_SENSOR_SCHEMA = sensor.sensor_schema(
    accuracy_decimals=0,
)

ACCEL_SENSOR_SCHEMA = sensor.sensor_schema(
    unit_of_measurement=UNIT_METER_PER_SECOND_SQUARED,
    accuracy_decimals=3,
    state_class=STATE_CLASS_MEASUREMENT,
)

GYRO_SENSOR_SCHEMA = sensor.sensor_schema(
    unit_of_measurement="deg/s",
    accuracy_decimals=3,
    state_class=STATE_CLASS_MEASUREMENT,
)

CONFIG_SCHEMA = (
    cv.Schema(
        {
            cv.GenerateID(): cv.declare_id(BNO085Component),
            cv.Optional(CONF_ROLL): ANGLE_SENSOR_SCHEMA,
            cv.Optional(CONF_PITCH): ANGLE_SENSOR_SCHEMA,
            cv.Optional(CONF_YAW): ANGLE_SENSOR_SCHEMA,
            cv.Optional(CONF_QUATERNION_W): QUATERNION_SENSOR_SCHEMA,
            cv.Optional(CONF_QUATERNION_X): QUATERNION_SENSOR_SCHEMA,
            cv.Optional(CONF_QUATERNION_Y): QUATERNION_SENSOR_SCHEMA,
            cv.Optional(CONF_QUATERNION_Z): QUATERNION_SENSOR_SCHEMA,
            cv.Optional(CONF_ACCURACY): ACCURACY_SENSOR_SCHEMA,
            cv.Optional(CONF_CALIBRATION_STATUS): CALIBRATION_STATUS_SENSOR_SCHEMA,
            cv.Optional(CONF_LINEAR_ACCEL_X): ACCEL_SENSOR_SCHEMA,
            cv.Optional(CONF_LINEAR_ACCEL_Y): ACCEL_SENSOR_SCHEMA,
            cv.Optional(CONF_LINEAR_ACCEL_Z): ACCEL_SENSOR_SCHEMA,
            cv.Optional(CONF_GYRO_X): GYRO_SENSOR_SCHEMA,
            cv.Optional(CONF_GYRO_Y): GYRO_SENSOR_SCHEMA,
            cv.Optional(CONF_GYRO_Z): GYRO_SENSOR_SCHEMA,
            cv.Optional(
                CONF_ROTATION_VECTOR_INTERVAL, default="100ms"
            ): cv.positive_time_period_milliseconds,
            cv.Optional(
                CONF_LINEAR_ACCELERATION_INTERVAL, default="100ms"
            ): cv.positive_time_period_milliseconds,
            cv.Optional(
                CONF_GYROSCOPE_INTERVAL, default="100ms"
            ): cv.positive_time_period_milliseconds,
        }
    )
    .extend(cv.polling_component_schema("100ms"))
    .extend(i2c.i2c_device_schema(0x4A))
)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await i2c.register_i2c_device(var, config)

    if CONF_ROLL in config:
        sens = await sensor.new_sensor(config[CONF_ROLL])
        cg.add(var.set_roll_sensor(sens))
    if CONF_PITCH in config:
        sens = await sensor.new_sensor(config[CONF_PITCH])
        cg.add(var.set_pitch_sensor(sens))
    if CONF_YAW in config:
        sens = await sensor.new_sensor(config[CONF_YAW])
        cg.add(var.set_yaw_sensor(sens))

    if CONF_QUATERNION_W in config:
        sens = await sensor.new_sensor(config[CONF_QUATERNION_W])
        cg.add(var.set_quaternion_w_sensor(sens))
    if CONF_QUATERNION_X in config:
        sens = await sensor.new_sensor(config[CONF_QUATERNION_X])
        cg.add(var.set_quaternion_x_sensor(sens))
    if CONF_QUATERNION_Y in config:
        sens = await sensor.new_sensor(config[CONF_QUATERNION_Y])
        cg.add(var.set_quaternion_y_sensor(sens))
    if CONF_QUATERNION_Z in config:
        sens = await sensor.new_sensor(config[CONF_QUATERNION_Z])
        cg.add(var.set_quaternion_z_sensor(sens))

    if CONF_ACCURACY in config:
        sens = await sensor.new_sensor(config[CONF_ACCURACY])
        cg.add(var.set_accuracy_sensor(sens))
    if CONF_CALIBRATION_STATUS in config:
        sens = await sensor.new_sensor(config[CONF_CALIBRATION_STATUS])
        cg.add(var.set_calibration_status_sensor(sens))

    if CONF_LINEAR_ACCEL_X in config:
        sens = await sensor.new_sensor(config[CONF_LINEAR_ACCEL_X])
        cg.add(var.set_linear_accel_x_sensor(sens))
    if CONF_LINEAR_ACCEL_Y in config:
        sens = await sensor.new_sensor(config[CONF_LINEAR_ACCEL_Y])
        cg.add(var.set_linear_accel_y_sensor(sens))
    if CONF_LINEAR_ACCEL_Z in config:
        sens = await sensor.new_sensor(config[CONF_LINEAR_ACCEL_Z])
        cg.add(var.set_linear_accel_z_sensor(sens))

    if CONF_GYRO_X in config:
        sens = await sensor.new_sensor(config[CONF_GYRO_X])
        cg.add(var.set_gyro_x_sensor(sens))
    if CONF_GYRO_Y in config:
        sens = await sensor.new_sensor(config[CONF_GYRO_Y])
        cg.add(var.set_gyro_y_sensor(sens))
    if CONF_GYRO_Z in config:
        sens = await sensor.new_sensor(config[CONF_GYRO_Z])
        cg.add(var.set_gyro_z_sensor(sens))

    cg.add(
        var.set_rotation_vector_interval_ms(
            config[CONF_ROTATION_VECTOR_INTERVAL].total_milliseconds
        )
    )
    cg.add(
        var.set_linear_acceleration_interval_ms(
            config[CONF_LINEAR_ACCELERATION_INTERVAL].total_milliseconds
        )
    )
    cg.add(
        var.set_gyroscope_interval_ms(
            config[CONF_GYROSCOPE_INTERVAL].total_milliseconds
        )
    )

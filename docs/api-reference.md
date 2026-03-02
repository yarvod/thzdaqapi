# API Reference

Полный перечень классов устройств и публичных методов.

## `thzdaqapi.Agilent.signal_generator`

### `SignalGenerator`

```python
__init__(self, host: str = '169.254.156.103', gpib: int = 19, adapter: str = settings.PROLOGIX_ETHERNET, port: int = 1234, *args: object, **kwargs: object) -> None
idn(self) -> str
test(self) -> bool
reset(self) -> str
get_rf_output_state(self) -> bool
set_rf_output_state(self, value: bool) -> None
get_frequency(self) -> float
set_frequency(self, value: float) -> None
get_attenuation_level(self) -> float
set_attenuation_level(self, value: float) -> None
get_alc_level(self) -> float
set_alc_level(self, value: float) -> None
get_amplitude(self) -> float
set_amplitude(self, value: float) -> None
set_power(self, value: float) -> None
get_power(self) -> float
get_oem_status(self) -> str
set_oem_status(self, value: str) -> None
get_oem_frequency_start(self) -> float
set_oem_frequency_start(self, value: float) -> None
get_oem_frequency_stop(self) -> float
set_oem_frequency_stop(self, value: float) -> None
get_oem_multiplier(self) -> float
set_oem_multiplier(self, value: float) -> None
```

## `thzdaqapi.Arduino.grid`

### `GridDevice`

```python
__init__(self, host: str = DEFAULT_HOST, adapter: str = HTTP, current_angle: float = 0.0, *args: object, **kwargs: object) -> None
rotate(self, angle: float = 90, finish: bool = False, relative: bool = False) -> None | float
rotate_relative(self, delta_angle: float) -> None | float
test(self) -> bool
scan_ports() -> None
```

## `thzdaqapi.Chopper.chopper_ethernet`

### `ChopperEthernet`

```python
__init__(self, host: str = '169.254.54.24', port: int = 1111, baudrate: int = 9600, slave_address: int = 1) -> None
init_client(self) -> None
read_di23(self) -> Union[None, Tuple[bool, bool]]
align_to_hot(self) -> None
align_to_cold(self) -> None
```

## `thzdaqapi.Chopper.chopper_sync`

### `Chopper`

```python
__init__(self, host: str = None, port: Union[str, int] = DEFAULT_SERIAL_PORT, baudrate: int = 9600, slave_address: int = 1, *args: object, **kwargs: object) -> None
init_client(self) -> None
connect(self) -> bool
close(self) -> None
save_parameters_to_eeprom(self) -> None
motor_direction(self, param: object) -> None
jog_speed(self, param: object) -> None
jog_acc_dec_time(self, param: object) -> None
jogCW(self) -> None
jogCCW(self) -> None
emergency_stop(self) -> None
set_origin(self) -> None
get_actual_pos(self) -> int
get_actual_speed(self) -> float
path0(self, angle: float = 90, align: bool = True) -> None
path0_slow(self, angle: float = 90) -> None
set_frequency(self, frequency: float = 1) -> None
path1(self) -> None
path2(self) -> None
go_to_pos(self, pulse: int) -> None
align(self) -> None
```

## `thzdaqapi.Keithley.multimeter`

### `Multimeter`

```python
__init__(self, host: str = '169.254.156.103', gpib: int = 26, adapter: str = settings.PROLOGIX_ETHERNET, *args: object, **kwargs: object) -> None
idn(self) -> object
tst(self) -> object
test(self) -> bool
set_range(self, value: Literal['R0', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7']) -> None
set_function(self, value: Literal['F0', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6']) -> None
get_voltage(self) -> float
```

## `thzdaqapi.Keithley.power_supply`

### `PowerSupply`

```python
__init__(self, host: str = '169.254.156.103', gpib: int = 22, adapter: str = settings.PROLOGIX_ETHERNET, *args: object, **kwargs: object) -> None
idn(self) -> object
reset(self) -> None
test(self) -> bool
set_output_state(self, value: int) -> None
get_output_state(self) -> object
get_current(self) -> float
get_sour_current(self) -> float
get_voltage(self) -> float
get_sour_voltage(self) -> float
set_current(self, current: float) -> None
set_voltage(self, voltage: float) -> None
```

## `thzdaqapi.LakeShore.temperature_controller`

### `TemperatureController`

```python
__init__(self, host: str = '169.254.0.56', gpib: int = None, adapter: str = SOCKET, delay: object = 0, *args: object, **kwargs: object) -> None
idn(self) -> str
test(self) -> bool
get_mode(self) -> str
set_mode(self, value: int) -> None
get_temperature_a(self) -> float
get_temperature_c(self) -> float
get_temperature_b(self) -> float
get_heater_output(self, output: int = 1) -> object
get_heater_setup(self, output: int = 1) -> Dict
heater_setup(self, output: int = 1, resistance: int = 1, max_current: int = 1, max_user_current: float = 0, current_power: int = 1) -> None
get_heater_status(self, output: int = 1) -> int
get_heater_range(self, output: int = 1) -> int
set_heater_range(self, output: int = 1, value: int = 1) -> None
get_control_point(self, output: int = 1) -> float
set_control_point(self, value: float, output: int = 1) -> None
get_manual_output(self, output: int = 1) -> float
set_manual_output(self, value: float, output: int = 1) -> None
get_out_mode(self, output: Literal[1, 2, 3, 4] = 1) -> dict
set_out_mode(self, output: Literal[1, 2, 3, 4] = 1, mode: Literal[0, 1, 2, 3, 4, 5] = 1, input_: Literal[0, 1, 2, 3, 4, 5, 6, 7, 8] = 1, powerup_enable: Literal[0, 1] = 1) -> None
```

## `thzdaqapi.NationalInstruments.yig_filter`

### `NiYIGManager`

```python
__init__(self, host: str = DEFAULT_NI_IP, prefix: str = DEFAULT_NI_PREFIX) -> None
test(self) -> bool
get_devices(self) -> object
start_task(self, device: str = 'Dev1') -> object
stop_task(self, device: str = 'Dev1') -> object
close_task(self, device: str = 'Dev1') -> object
write_task(self, value: int, yig: YigSelector = 'yig_1', device: str = 'Dev1') -> object
device_reset(self, device: str = 'Dev1') -> object
set_frequency(self, frequency: Frequency, yig: YigSelector = 'yig_1') -> Optional[float]
```

## `thzdaqapi.Pfeiffer.data_types`

### `BaseType`

```python
__init__(self, data: Any = None, instance: Any = None) -> None
value(self) -> object
value_device(self) -> object
to_python(self, value: Any) -> None
to_device(self, value: Any) -> None
```

### `BooleanOld`

```python
to_python(self, value: str) -> bool
to_device(self, value: bool) -> str
```

### `UInteger`

```python
to_python(self, value: str) -> int
to_device(self, value: int) -> str
```

### `UReal`

```python
to_python(self, value: Any) -> float
to_device(self, value: Any) -> str
```

### `UExpo`

```python
to_python(self, value: Any) -> float
to_device(self, value: Any) -> None
```

### `String`

```python
to_python(self, value: Any) -> str
to_device(self, value: Any) -> str
```

### `BooleanNew`

```python
to_python(self, value: Any) -> bool
to_device(self, value: Any) -> str
```

### `UShortInt`

```python
to_python(self, value: Any) -> int
to_device(self, value: Any) -> str
```

### `UExpoNew`

```python
to_python(self, value: Any) -> float
to_device(self, value: Any) -> None
```

### `String16`

```python
to_python(self, value: Any) -> str
to_device(self, value: Any) -> str
```

### `String8`

```python
to_python(self, value: Any) -> str
to_device(self, value: Any) -> str
```

## `thzdaqapi.Pfeiffer.hicube80`

### `HiCube`

```python
__init__(self, port: str = 'COM20', baudrate: int = 9600, *args: object, **kwargs: object) -> None
init_client(self) -> None
connect(self) -> bool
close(self) -> None
parse_data(self, msg: str) -> Union[None, Dict]
read_data(self) -> Union[Dict, None]
get_query_telegram(self, reg: int, slv: int) -> str
get_parameter(self, param: Union[str, int]) -> Dict
get_control_telegram(self, reg: str, data: Any, slv: str) -> Union[str, None]
get_data(self, reg: int, slv: int) -> object
```

## `thzdaqapi.Pfeiffer.protocol`

### `InvalidCharError`

```python
```

### `ErrorCode`

```python
```

### Module Functions

```python
enable_valid_char_filter() -> object
disable_valid_char_filter() -> object
read_error_code(s: object, addr: object, valid_char_filter: object = None) -> object
read_software_version(s: object, addr: object, valid_char_filter: object = None) -> object
read_gauge_type(s: object, addr: object, valid_char_filter: object = None) -> object
read_pressure(s: object, addr: object, valid_char_filter: object = None) -> object
write_pressure_setpoint(s: object, addr: object, val: object, valid_char_filter: object = None) -> object
read_correction_value(s: object, addr: object, valid_char_filter: object = None) -> object
write_correction_value(s: object, addr: object, val: object, valid_char_filter: object = None) -> object
```

## `thzdaqapi.Pfeiffer.tc110`

### `TC110`

```python
__init__(self, device_id: object = 1, port: object = None, autoconnect: object = True) -> None
connect(self, device_id: object = 1, port: object = None) -> None
receive_message(self) -> object
send_message(self, command: object, device_id: object = None, query_only: object = True, payload: object = '=?') -> object
cast(payload: object, command: object) -> object
get_fromkey(self, command_key: object, device_id: object = None) -> object
get_pressure(self, device_id: object = None) -> object
get_speed(self, device_id: object = None) -> object
get_power(self, device_id: object = None) -> object
get_current(self, device_id: object = None) -> object
start(self, device_id: object = None) -> object
stop(self, device_id: object = None) -> object
toggle(self, device_id: object = None) -> object
get_running(self, device_id: object = None) -> object
get_status(self, device_id: object = None) -> object
run_timed(self, seconds: object) -> None
close(self) -> None
```

### `BoolTimer`

```python
__init__(self, interval: object, initial_state: object = True) -> None
cancel(self) -> None
run(self) -> None
```

## `thzdaqapi.Rigol.DP832A`

### `PowerSupplyDP832A`

```python
__init__(self, host: str = '169.254.0.14', gpib: int = None, adapter: str = settings.SOCKET, *args: object, **kwargs: object) -> None
idn(self) -> object
test(self) -> bool
set_current(self, channel: int, current: float) -> None
get_current(self, channel: int) -> float
set_voltage(self, channel: int, voltage: float) -> None
get_voltage(self, channel: int) -> float
measure_all(self, channel: int) -> List[float]
measure_current(self, channel: int) -> float
measure_voltage(self, channel: int) -> float
measure_power(self, channel: int) -> float
get_output(self, channel: int) -> str
set_output(self, channel: int, value: bool) -> None
```

## `thzdaqapi.RohdeSchwarz.power_meter_nrx`

### `NRXPowerMeter`

```python
__init__(self, host: str = '169.254.2.20', gpib: int = None, adapter: str = SOCKET, port: int = 5025, aperture_time: float = 50, *args: object, **kwargs: object) -> None
reset(self) -> None
configure(self) -> None
idn(self) -> object
test(self) -> object
get_power(self) -> float
get_conf(self) -> object
fetch(self) -> float
set_lower_limit(self, limit: float) -> None
set_upper_limit(self, limit: float) -> None
set_filter_state(self, value: int = 0) -> None
set_filter_time(self, time: float = 0.05) -> None
set_aperture_time(self, time: float = 50) -> None
set_power_units(self, value: object = Literal['DBM', 'DBUV', 'W']) -> None
get_power_units(self) -> object
```

## `thzdaqapi.RohdeSchwarz.power_supply`

### `PowerSupplyHMP2030`

```python
__init__(self, host: str = '169.254.0.30', gpib: int = None, adapter: str = settings.SOCKET_SINGLE, *args: object, **kwargs: object) -> None
idn(self) -> object
reset(self) -> None
test(self) -> bool
set_channel(self, channel: HMP2030_CHANNEL_TYPES) -> None
get_channel(self) -> int
set_output_state(self, channel: HMP2030_CHANNEL_TYPES, value: bool) -> None
set_output_states(self, value: bool) -> None
set_global_output_state(self, value: bool) -> None
select_channels(self, value: bool) -> None
get_output_state(self, channel: HMP2030_CHANNEL_TYPES) -> bool
get_voltage(self, channel: HMP2030_CHANNEL_TYPES) -> float
get_current(self, channel: HMP2030_CHANNEL_TYPES) -> float
get_voltage_current(self, channel: HMP2030_CHANNEL_TYPES) -> tuple
get_source_voltage(self, channel: HMP2030_CHANNEL_TYPES) -> float
get_source_current(self, channel: HMP2030_CHANNEL_TYPES) -> float
get_source_voltage_current(self, channel: HMP2030_CHANNEL_TYPES) -> tuple
measure_all(self, channel: HMP2030_CHANNEL_TYPES) -> tuple
```

## `thzdaqapi.RohdeSchwarz.spectrum_fsek30`

### `SpectrumBlock`

```python
__init__(self, host: str, gpib: int = None, adapter: str = settings.PROLOGIX_ETHERNET, *args: object, **kwargs: object) -> None
idn(self) -> str
reset(self) -> None
test(self) -> bool
tst(self) -> object
peak_search(self) -> None
get_peak_freq(self) -> float
get_peak_power(self) -> float
get_data(self, trace: str = 'TRACE1') -> object
get_trace_data(self, trace: str = 'TRACE1', start: float = None, stop: float = None) -> Tuple[List[float], List[float]]
set_video_bw(self, value: float) -> None
set_resolution_bw(self, value: float) -> None
set_video_bw_auto(self, value: bool) -> object
set_start_frequency(self, value: float) -> None
get_start_frequency(self) -> float
set_stop_frequency(self, value: float) -> None
get_stop_frequency(self) -> float
set_center_frequency(self, value: float) -> None
get_center_frequency(self) -> float
set_span_frequency(self, value: float) -> None
get_span_frequency(self) -> float
get_average_mode(self) -> object
set_average_mode(self, value: Literal['LIN', 'LOG', 'POW']) -> None
set_single_sweep_mode(self) -> None
set_continuous_sweep_mode(self) -> None
get_sweep_mode(self) -> str
trigger(self) -> None
```

## `thzdaqapi.RohdeSchwarz.vna`

### `VNABlock`

```python
__init__(self, host: str = '169.254.106.189', gpib: int = None, adapter: str = SOCKET, port: int = 5025, *args: object, **kwargs: object) -> None
idn(self) -> str
test(self) -> bool
set_sweep(self, points: int = DEFAULT_POINTS) -> None
get_sweep(self) -> int
set_average_status(self, value: bool, channel: int = 1) -> None
set_average_count(self, value: int, channel: int = 1) -> None
set_channel_format(self, form: str = DEFAULT_CHANNEL_FORMAT) -> None
get_channel_format(self) -> object
set_power(self, power: float = DEFAULT_POWER) -> None
get_power(self) -> object
get_start_frequency(self) -> float
get_stop_frequency(self) -> float
set_start_frequency(self, freq: float) -> None
set_stop_frequency(self, freq: float) -> None
set_parameter(self, parameter: str = 'S11', trace: str = 'Trc1', channel: int = 1) -> None
get_parameter_catalog(self, channel: int = 1) -> Dict[str, str]
get_data(self) -> Dict
```

## `thzdaqapi.SRS.LockIn_SR830`

### `LockIn`

```python
__init__(self, host: str = '', gpib: int = 8, adapter: str = settings.PROLOGIX_ETHERNET, port: int = None, *args: object, **kwargs: object) -> None
idn(self) -> object
get_out3(self) -> float
```

## `thzdaqapi.Scontel.sis_block`

### `SisBlock`

```python
__init__(self, host: str = DEFAULT_HOST, port: int = DEFAULT_PORT, adapter: str = settings.SOCKET, bias_dev: str = DEFAULT_BIAS_DEV, ctrl_dev: str = DEFAULT_CTRL_DEV, offset_voltage: float = 0, offset_current: float = 0, **kwargs: object) -> None
connect(self) -> None
disconnect(self) -> None
manipulate(self, cmd: str) -> str
get_ctrl_short_status(self) -> object
set_ctrl_short_status(self, status: str) -> object
get_bias_short_status(self) -> object
set_bias_short_status(self, status: str) -> object
get_bias_data(self) -> object
get_ctrl_data(self) -> object
test_bias(self) -> object
test_ctrl(self) -> object
test(self) -> bool
set_ctrl_current(self, curr: float) -> object
get_ctrl_current(self) -> Union[float, None]
get_bias_current(self) -> Union[float, None]
get_bias_voltage(self) -> Union[float, None]
set_bias_voltage(self, volt: float) -> None
get_resistance(self) -> float
set_bias_voltage_iterative(self, desired_voltage: object, tolerance: object = 0.001, max_iterations: object = 500) -> Optional[float]
```

## `thzdaqapi.Scontel.sis_block_stream`

### Module Functions

```python
run_stream(hostname: str = host, host_port: int = port, iterations: int = 1000) -> int
```

## `thzdaqapi.Sumitomo.Compressor`

### `Compressor`

```python
__init__(self) -> None
read_all_temperatures(self) -> None
read_all_pressures(self) -> None
read_status_bits(self) -> None
turn_on(self) -> None
turn_off(self) -> None
reset(self) -> None
cold_head_run(self) -> None
cold_head_pause(self) -> None
cold_head_pause_off(self) -> None
```

## `thzdaqapi.Sumitomo.f70_rest`

### `F70Rest`

```python
__init__(self, host: str = '192.168.129.106', port: int = 21024, adapter: str = settings.HTTP, adapter_instance: object = None, *args: object, **kwargs: object) -> None
test(self) -> bool
get_temperatures(self) -> Dict[str, List]
get_pressures(self) -> Dict[str, List]
turn_on(self) -> Union[None, str]
turn_off(self) -> Union[None, str]
```

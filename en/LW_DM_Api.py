from LW_DM_Type import *
import platform
import numpy as np
from typing import Callable
from typing import Tuple
from typing import List


gCallbackFuncList = []
gUserDataList = []


def getStrFromBytes(arg:bytes) -> str:
    """
    Convert a C-style byte string to a Python string.

    Args:
        arg (bytes): C-style string (bytes).

    Returns:
        str: Decoded Python string or None if decoding fails.
    """
    for encoding in ['utf-8', 'gbk', 'ascii', 'utf-16', 'gb2312', 'iso-8859-1', 'utf-32']:
        try:
            return arg.decode(encoding)
        except UnicodeDecodeError:
            continue
    return None



class DeviceInfo:
    """
    Device information structure.
    """
    def __init__(self, arg:LWDeviceInfo):
        self.handle:int = arg.handle
        self.sn:str = arg.sn.decode('utf-8')
        self.type:str = arg.type.decode('utf-8')
        self.ip:str = arg.ip.decode('utf-8')
        self.local_ip:str = arg.local_ip.decode('utf-8')

    def __str__(self):
        return str("{{ {}: {}, {}: {}, {}: {}, {}: {}, {}: {} }}"
                   ).format("Device Handle", self.handle, "Serial Number", self.sn, "Device Type", self.type,
                            "Device IP", self.ip, "Local IP", self.local_ip)


class FilterParam:
    """
    Filter parameter structure.
    """
    def __init__(self, arg:LWFilterParam):
        self.enable:bool = arg.enable
        self.threshold:int = arg.threshold

    def __str__(self):
        return f'{{ enabled: {self.enable}, threshold: {self.threshold} }}'
    

class TriggerFilterParam:
    """
    Hardware trigger filter parameter structure.
    """
    def __init__(self, arg1:int, arg2:int):
        self.duration:int = arg1
        self.interval:int = arg2

    def __str__(self):
        return f'{{ signal_duration: {self.duration}, signal_interval: {self.interval} }}'


class TimeStamp:
    """
    Timestamp structure.
    """
    def __init__(self, arg:LWTimeStamp):
        self.sec:int = arg.tv_sec
        self.usec:int = arg.tv_usec

    def __str__(self):
        return f'{{ sec: {self.sec}, usec: {self.usec} }}'


class Temperature:
    """
    Temperature structure.
    """
    def __init__(self, arg:LWTemperature):
        self.laser1:float = round(arg.laser1, 1)
        self.laser2:float = round(arg.laser2, 1)
        self.chip:float = round(arg.chip, 1)

    def __str__(self):
        return f'{{ Laser1: {self.laser1}℃, Laser2: {self.laser2}℃, Chip: {self.chip}℃ }}'


class NetworkInfo:
    """
    Network configuration structure.
    """
    def __init__(self, arg:LWNetworkInfo):
        self.type:int = int.from_bytes(arg.type, 'little')
        self.ip:str = arg.ip.decode('utf-8')
        self.netmask:str = arg.netmask.decode('utf-8')

    def __str__(self):
        val = 'Static' if self.type > 0 else 'Dynamic'
        return f'{{ IPv4 address type: {val}, IPv4 address: {self.ip}, Netmask: {self.netmask} }}'
    

class IntrinsicParam:
    """
    Camera intrinsic parameters structure.
    """
    def __init__(self, arg:LWSensorIntrinsicParam):
        self.fx:float = round(arg.fx, 6)
        self.fy:float = round(arg.fy, 6)
        self.cx:float = round(arg.cx, 6)
        self.cy:float = round(arg.cy, 6)
        self.k1:float = round(arg.k1, 6)
        self.k2:float = round(arg.k2, 6)
        self.k3:float = round(arg.k3, 6)
        self.p1:float = round(arg.p1, 6)
        self.p2:float = round(arg.p2, 6)

    def __str__(self):
        return str('{{ fx: {}, fy:{}, cx: {}, cy: {}, k1: {}, k2: {}, k3: {}, p1: {}, p2: {} }}' \
                   ).format(self.fx, self.fy, self.cx, self.cy, self.k1, self.k2, self.k3, self.p1, self.p2)


class ExtrinsicParam:
    """
    Camera extrinsic parameters structure.
    """
    def __init__(self, arg:LWSensorExtrinsicParam):
        self.rMatrix:List[float] = [[round(arg.rotation[0], 6), round(arg.rotation[1], 6), round(arg.rotation[2], 6)], \
                                    [round(arg.rotation[3], 6), round(arg.rotation[4], 6), round(arg.rotation[5], 6)], \
                                    [round(arg.rotation[6], 6), round(arg.rotation[7], 6), round(arg.rotation[8], 6)]]
        self.tMatrix:List[float] = [round(arg.translation[0], 6), round(arg.translation[1], 6), round(arg.translation[2], 6)]

    def __str__(self):
        return f'{{ rotation_matrix: {self.rMatrix}, translation_vector: {self.tMatrix} }}'


class IMU:
    """
    IMU data structure.
    """
    def __init__(self, arg:LWIMUData):
        self.xAxisACC:float = round(arg.xAxisACC, 3)
        self.yAxisACC:float = round(arg.yAxisACC, 3)
        self.zAxisACC:float = round(arg.zAxisACC, 3)
        self.xAxisGyro:float = round(arg.xAxisGyro, 3)
        self.yAxisGyro:float = round(arg.yAxisGyro, 3)
        self.zAxisGyro:float = round(arg.zAxisGyro, 3)
        self.yawAngle:float = round(arg.yawAngle, 5)
        self.rollAngle:float = round(arg.rollAngle, 5)
        self.pitchAngle:float = round(arg.pitchAngle, 5)

    def __str__(self):
        return str('{{ ' \
        'x-axis acceleration (g*10^-3): {}, y-axis acceleration (g*10^-3): {}, z-axis acceleration (g*10^-3): {}, ' \
        'x-axis angular velocity (mdps): {}, y-axis angular velocity (mdps): {}, z-axis angular velocity (mdps): {}, ' \
        'yaw angle (°): {}, roll angle (°): {}, pitch angle (°): {} ' \
        '}}').format(self.xAxisACC, self.yAxisACC, self.zAxisACC, self.xAxisGyro, self.yAxisGyro, self.zAxisGyro, \
                     self.yawAngle, self.rollAngle, self.pitchAngle)


class Area:
    """
    Represents a detected pallet area.
    """
    def __init__(self, arg:LWPalletAreaData):
        self.x:int = arg.x
        self.y:int = arg.y
        self.w:int = arg.w
        self.h:int = arg.h
        self.confidence:float = round(arg.conf, 2)

    def __str__(self):
        return f'{{top_left: ({self.x}, {self.y}), width: {self.w}, height: {self.h}, confidence: {self.confidence}}}'


class PalletPose:
    """
    Pallet pose information structure.
    """
    def __init__(self, arg:LWPalletPoseData):
        self.x:float = round(arg.x, 4)
        self.y:float = round(arg.y, 4)
        self.z:float = round(arg.z, 4)
        self.rx:float = round(arg.rx, 2)
        self.ry:float = round(arg.ry, 2)
        self.rz:float = round(arg.rz, 2)
        self.cx:float = round(arg.cx, 2)
        self.cy:float = round(arg.cy, 2)
        self.area = Area(arg.box)

    def __str__(self):
        return str('{{' \
        'center: ({}, {}, {}), yoz rotation around x: {}, yoz rotation around y: {}, yoz rotation around z: {}, ' \
        'IR center pixel: ({}, {}), pallet area: {} ' \
        '}}').format(self.x, self.y, self.z, self.rx, self.ry, self.rz, self.cx, self.cy, self.area)


class Pallet:
    """
    Pallet detection information structure.
    """
    def __init__(self, arg1:c_int32, arg2:c_int32, arg3:List[LWPalletPoseData]):
        self.identifyNumber:int = arg1
        self.errorCode:int = arg2
        self.poseData:List[PalletPose] = []
        for i in range(0, self.identifyNumber):
            self.poseData.append(PalletPose(arg3[i]))

    def __str__(self):
        # convert list to string representation
        list_str = ', '.join(str(item) for item in self.poseData)
        return f'{{ pallet_count: {self.identifyNumber}, error_code: {self.errorCode}, pose_data: [ {list_str} ] }}'


class ParsingData:
    """
    Structure for parsed frame data.
    """
    def __init__(self, frame:LWFrameData):
        self.width:int = frame.width
        self.height:int = frame.height
        self.frameIndex:int = frame.frameIndex
        self.timestamp = TimeStamp(frame.timestamp)
        self.temperature:Temperature = None
        self.imu:IMU = None
        self.pallet:Pallet = None
        if LWPixelFormat(frame.pixelFormat) is LWPixelFormat.LW_PIXEL_FORMAT_USHORT:
            self.data = np.ctypeslib.as_array(cast(frame.pFrameData, POINTER(c_uint16)), shape=(self.height, self.width))
        elif LWPixelFormat(frame.pixelFormat) is LWPixelFormat.LW_PIXEL_FORMAT_VECTOR3F:
            self.data = np.ctypeslib.as_array(cast(frame.pFrameData, POINTER(c_float)), shape=(self.height*self.width, 3))
        elif LWPixelFormat(frame.pixelFormat) is LWPixelFormat.LW_PIXEL_FORMAT_UCHAR:
            self.data = np.ctypeslib.as_array(cast(frame.pFrameData, POINTER(c_uint8)), shape=(self.height, self.width))
        elif LWPixelFormat(frame.pixelFormat) is LWPixelFormat.LW_PIXEL_FORMAT_RGB888:
            self.data = np.ctypeslib.as_array(cast(frame.pFrameData, POINTER(c_uint8)), shape=(self.height, self.width, 3))
            return
        # TOF built-in data
        self.temperature = Temperature(frame.temperature)
        self.imu = IMU(frame.pVariant.contents.imuData)
        # pallet detection data
        if frame.pVariant.contents.identifyEnable:
            self.pallet = Pallet(frame.pVariant.contents.identifyNumber, \
                                 frame.pVariant.contents.errorCode, \
                                 frame.pVariant.contents.poseData)

    def __str__(self):
        return str("{:<10}: {}\n{:<10}: {}\n{:<11}: {}\n{:<11}: {}\n{:<12}: {}\n{:<12}: {}\n{:<8}: {}\n{:<12}: ↓\n{}\n"
                   ).format("Width", self.width, "Height", self.height, "Frame index", self.frameIndex, \
                            "Timestamp", self.timestamp, "Temperature", self.temperature, "IMU pose", self.imu, \
                            "Pallet info", self.pallet, "Data", self.data)


class LWDM3DCamera:
    """
    Class to manage a 3D camera.
    """
    def __init__(self, libname:str):
        self.dm_sdk = None
        system_ = platform.system().lower()
        machine_ = platform.machine().lower()
        if (system_ == 'windows' or system_ == 'linux') and (
                machine_ == 'amd64' or machine_ == 'x86_64' or machine_ == 'aarch64'):
            if (".dll" not in libname) and (system_ == 'windows'):
                raise Exception('Unable to load dynamic libraries for Windows.')
            if (".so" not in libname) and (system_ == 'linux'):
                raise Exception('Unable to load dynamic libraries for Linux.')
            self.dm_sdk = cdll.LoadLibrary(libname)
            self.dm_sdk.LWInitializeResources()
        else:
            raise Exception('do not supported OS', system_, machine_)

    def __del__(self):
        if self.dm_sdk is not None:
            self.dm_sdk.LWCleanupResources()

    def LWGetDeviceInfoList(self) -> Tuple[int, List[DeviceInfo]]:
        """
        Get a list of all available devices.

        Returns:
            Tuple[int,List[DeviceInfo]]: Return code and device info list.
        """
        filledCount = c_int32()
        array_type = LWDeviceInfo * 255
        deviceInfoArr = array_type()
        ret = self.dm_sdk.LWGetDeviceInfoList(deviceInfoArr, 255, byref(filledCount))
        deviceInfoList = []
        for i in range(0, filledCount.value):
            deviceInfoList.append(DeviceInfo(deviceInfoArr[i]))
        return ret, deviceInfoList

    def LWFindDevices(self) -> Tuple[int, List[int]]:
        """
        Find all available devices. Deprecated: use "LWGetDeviceInfoList" instead.

        Returns:
            Tuple[int,List[int]]: Return code and list of device handles.
        """
        filledCount = c_int32()
        array_type = c_uint64 * 255
        handleListArr = array_type()
        ret = self.dm_sdk.LWFindDevices(handleListArr, 255, byref(filledCount))
        handleList = []
        for i in range(0, filledCount.value):
            handleList.append(handleListArr[i])
        return ret, handleList

    def LWOpenDevice(self, handle:int) -> int:
        """
        Open a device.
        
        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWOpenDevice(c_uint64(handle))

    def LWCloseDevice(self, handle:int) -> int:
        """
        Close a device.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWCloseDevice(c_uint64(handle))

    def LWReconnectDevice(self, handle:int, timeout:int) -> int:
        """
        Reconnect a device after a network disconnection.

        Args:
            handle (int): Device handle.
            timeout (int): Reconnect timeout in milliseconds.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWReconnectDevice(c_uint64(handle), c_uint32(timeout))

    def LWRebootDevice(self, handle:int) -> int:
        """
        Reboot the device. After reboot the SDK will not reconnect automatically; the user must reopen the device.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWRebootDevice(c_uint64(handle))

    def LWSaveConfigureInfo(self, handle:int) -> int:
        """
        Save the device's current configuration (e.g. exposure, trigger mode, confidence filters) so it will load on next open.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSaveConfigureInfo(c_uint64(handle))

    def LWRemoveConfigureInfo(self, handle:int) -> int:
        """
        Remove saved configuration on the device.
        Note: The device will automatically reboot and load default settings; user must reopen the device.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWRemoveConfigureInfo(c_uint64(handle))

    def LWRestoreFactoryConfigureInfo(self, handle:int) -> int:
        """
        Restore factory settings. Compared to "LWRemoveConfigureInfo", this also resets network configuration.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWRestoreFactoryConfigureInfo(c_uint64(handle))

    def LWStartStream(self, handle:int) -> int:
        """
        Start device data stream.
        Note: Configure filters, trigger mode, exposure, etc. before starting; otherwise saved settings will be used.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWStartStream(c_uint64(handle))

    def LWStopStream(self, handle:int) -> int:
        """
        Stop the device data stream. After calling this no data can be obtained until the stream is started again.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWStopStream(c_uint64(handle))

    def LWHasRgbModule(self, handle:int) -> Tuple[int, bool]:
        """
        Check whether the device has an RGB module.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,bool]: Return code and boolean value.
        """
        isHasRGB = c_bool()
        return self.dm_sdk.LWHasRgbModule(c_uint64(handle), byref(isHasRGB)), isHasRGB.value

    def LWSoftTrigger(self, handle:int) -> int:
        """
        When stream is started, calling this triggers the device to send one frame (soft trigger mode required).

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSoftTrigger(c_uint64(handle))

    def LWSetDataReceiveType(self, handle:int, type:LWDataRecvType) -> int:
        """
        Set data receive type.

        Args:
            handle (int): Device handle.
            type (LWDataRecvType): Data receive type.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetDataReceiveType(c_uint64(handle), type.value)

    def LWSetTimeout(self, handle:int, timeout:int) -> int:
        """
        Set operation timeout for various operations.

        Args:
            handle (int): Device handle.
            timeout (int): Timeout in milliseconds.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetTimeout(c_uint64(handle), c_uint32(timeout))

    def LWSetTriggerMode(self, handle:int, mode:LWTriggerMode) -> int:
        """
        Set device trigger mode.

        Args:
            handle (int): Device handle.
            mode (LWTriggerMode): Trigger mode.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetTriggerMode(c_uint64(handle), mode.value)

    def LWGetTriggerMode(self, handle:int) -> Tuple[int, LWTriggerMode]:
        """
        Get current trigger mode of the device.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,LWTriggerMode]: Return code and trigger mode.
        """
        mode = c_uint32()
        return self.dm_sdk.LWGetTriggerMode(c_uint64(handle), byref(mode)), LWTriggerMode(mode.value)

    def LWSetExposureMode(self, handle:int, sensor_type:LWSensorType, mode:LWExposureMode) -> int:
        """
        Set exposure mode for a sensor.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Sensor type (TOF/RGB).
            mode (LWExposureMode): Exposure mode.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetExposureMode(c_uint64(handle), sensor_type.value, mode.value)

    def LWGetExposureMode(self, handle:int, sensor_type:LWSensorType) -> Tuple[int, LWExposureMode]:
        """
        Get current exposure mode for a sensor.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Sensor type (TOF/RGB).

        Returns:
            Tuple[int,LWExposureMode]: Return code and exposure mode.
        """
        mode = c_uint32()
        return self.dm_sdk.LWGetExposureMode(c_uint64(handle), sensor_type.value, byref(mode)), LWExposureMode(mode.value)

    def LWSetHDRMode(self, handle:int, mode:LWHDRMode) -> int:
        """
        Set HDR mode for the TOF sensor. Pay attention to max FPS for each mode (see LWHDRMode).
        Note: Must set before starting stream and set corresponding exposure times.

        Args:
            handle (int): Device handle.
            mode (LWHDRMode): HDR mode.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetHDRMode(c_uint64(handle), mode.value)

    def LWGetHDRMode(self, handle:int) -> Tuple[int, LWHDRMode]:
        """
        Get HDR mode of the TOF sensor.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,LWHDRMode]: Return code and HDR mode.
        """
        mode = c_uint32()
        return self.dm_sdk.LWGetHDRMode(c_uint64(handle), byref(mode)), LWHDRMode(mode.value)

    def LWSetTransformDepthToRgbEnable(self, handle:int, enabled:bool) -> int:
        """
        Enable or disable mapping depth data to RGB resolution.
        Note: The mapped depth image will have the same resolution as RGB.

        Args:
            handle (int): Device handle.
            enabled (bool): Enable flag.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetTransformDepthToRgbEnable(c_uint64(handle), c_bool(enabled))

    def LWSetTransformRgbToDepthEnable(self, handle:int, enabled:bool) -> int:
        """
        Enable or disable mapping RGB data to depth resolution.
        Note: The mapped RGB image will have the same resolution as depth.

        Args:
            handle (int): Device handle.
            enabled (bool): Enable flag.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetTransformRgbToDepthEnable(c_uint64(handle), c_bool(enabled))

    def LWSetFrameRate(self, handle:int, value:int) -> int:
        """
        Set the frame sending rate. Actual FPS may be lower due to network, device performance, etc.
        Note: Frame rate is negatively correlated with exposure time.

        Args:
            handle (int): Device handle.
            value (int): Frame rate value.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetFrameRate(c_uint64(handle), c_int32(value))

    def LWGetFrameRate(self, handle:int) -> Tuple[int, int]:
        """
        Get current frame sending rate.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and frame rate.
        """
        value = c_int32()
        return self.dm_sdk.LWGetFrameRate(c_uint64(handle), byref(value)), value.value

    def LWSetExposureTime(self, handle:int, sensor_type:LWSensorType, et_array:List[int]) -> int:
        """
        Set exposure times. Note number of exposure times depends on HDR mode.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Sensor type (TOF/RGB).
            et_array (List[int]): Exposure time list.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        if not isinstance(et_array, list):
            print("et_array is not list!")
            return -1
        arrLen = len(et_array)
        arr_type = c_int32 * arrLen
        etArray = arr_type()
        i = 0
        for value in et_array:
            etArray[i] = value
            i += 1
        return self.dm_sdk.LWSetExposureTime(c_uint64(handle), sensor_type.value, etArray, arrLen)

    def LWGetExposureTime(self, handle:int, sensor_type:LWSensorType) -> Tuple[int, List[int]]:
        """
        Get exposure times.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Sensor type (TOF/RGB).

        Returns:
            Tuple[int,List[int]]: Return code and exposure time list.
        """
        filledCount = c_int32()
        arr_type = c_int32 * 10
        etArray = arr_type()
        ret = self.dm_sdk.LWGetExposureTime(c_uint64(handle), sensor_type.value, byref(etArray), 10, byref(filledCount))
        etList = []
        for i in range(0, filledCount.value):
            etList.append(etArray[i])
        return ret, etList

    def LWSetTimeFilterParams(self, handle:int, enable:bool, threshold:int=9) -> int:
        """
        Set temporal mean filter parameters.

        Args:
            handle (int): Device handle.
            enable (bool): Enable flag.
            threshold (int, optional): Filter threshold, range: [2, 28].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        param = LWFilterParam(enable, threshold)
        return self.dm_sdk.LWSetTimeFilterParams(c_uint64(handle), param)

    def LWGetTimeFilterParams(self, handle:int) -> Tuple[int, FilterParam]:
        """
        Get temporal mean filter parameters.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,FilterParam]: Return code and filter parameters.
        """
        param = LWFilterParam()
        return self.dm_sdk.LWGetTimeFilterParams(c_uint64(handle), byref(param)), FilterParam(param)
            

    def LWSetTimeMedianFilterParams(self, handle:int, enable:bool, threshold:int=5) -> int:
        """
        Set temporal median filter parameters.

        Args:
            handle (int): Device handle.
            enable (bool): Enable flag.
            threshold (int, optional): Filter threshold, choices: 3,5,7,9.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        param = LWFilterParam(enable, threshold)
        return self.dm_sdk.LWSetTimeMedianFilterParams(c_uint64(handle), param)

    def LWGetTimeMedianFilterParams(self, handle:int) -> Tuple[int, FilterParam]:
        """
        Get temporal median filter parameters.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,FilterParam]: Return code and filter parameters.
        """
        param = LWFilterParam()
        return self.dm_sdk.LWGetTimeMedianFilterParams(c_uint64(handle), byref(param)), FilterParam(param)

    def LWSetSpatialFilterParams(self, handle:int, enable:bool, threshold:int=5) -> int:
        """
        Set spatial filter parameters.

        Args:
            handle (int): Device handle.
            enable (bool): Enable flag.
            threshold (int, optional): Filter threshold, choices: 3,5,7.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        param = LWFilterParam(enable, threshold)
        return self.dm_sdk.LWSetSpatialFilterParams(c_uint64(handle), param)

    def LWGetSpatialFilterParams(self, handle:int) -> Tuple[int, FilterParam]:
        """
        Get spatial filter parameters.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,FilterParam]: Return code and filter parameters.
        """
        param = LWFilterParam()
        return self.dm_sdk.LWGetSpatialFilterParams(c_uint64(handle), byref(param)), FilterParam(param)

    def LWSetFlyingPixelsFilterParams(self, handle:int, enable:bool, threshold:int=5) -> int:
        """
        Set flying pixels filter parameters.

        Args:
            handle (int): Device handle.
            enable (bool): Enable flag.
            threshold (int, optional): Filter threshold, range: [1, 64].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        param = LWFilterParam(enable, threshold)
        return self.dm_sdk.LWSetFlyingPixelsFilterParams(c_uint64(handle), param)

    def LWGetFlyingPixelsFilterParams(self, handle:int) -> Tuple[int, FilterParam]:
        """
        Get flying pixels filter parameters.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,FilterParam]: Return code and filter parameters.
        """
        param = LWFilterParam()
        return self.dm_sdk.LWGetFlyingPixelsFilterParams(c_uint64(handle), byref(param)), FilterParam(param)

    def LWSetConfidenceFilterParams(self, handle:int, enable:bool, threshold:int=15) -> int:
        """
        Set confidence filter parameters.

        Args:
            handle (int): Device handle.
            enable (bool): Enable flag.
            threshold (int, optional): Filter threshold, range: [1, 150].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        param = LWFilterParam(enable, threshold)
        return self.dm_sdk.LWSetConfidenceFilterParams(c_uint64(handle), param)

    def LWGetConfidenceFilterParams(self, handle:int) -> Tuple[int, FilterParam]:
        """
        Get confidence filter parameters.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,FilterParam]: Return code and filter parameters.
        """
        param = LWFilterParam()
        return self.dm_sdk.LWGetConfidenceFilterParams(c_uint64(handle), byref(param)), FilterParam(param)

    def LWSetIRGMMGain(self, handle:int, value:int) -> int:
        """
        Set IR gamma value.

        Args:
            handle (int): Device handle.
            value (int): Gamma value, range: [0, 255].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetIRGMMGain(c_uint64(handle), c_uint32(value))

    def LWGetIRGMMGain(self, handle:int) -> Tuple[int, int]:
        """
        Get IR gamma value.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and gamma value.
        """
        value = c_int32()
        return self.dm_sdk.LWGetIRGMMGain(c_uint64(handle), byref(value)), value.value

    def LWSetRgbSensorGain(self, handle:int, value:int) -> int:
        """
        Set RGB sensor gain.

        Args:
            handle (int): Device handle.
            value (int): Gain value, range: [16, 988].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetRgbSensorGain(c_uint64(handle), c_int32(value))

    def LWGetRgbSensorGain(self, handle:int) -> Tuple[int, int]:
        """
        Get RGB sensor gain.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and gain value.
        """
        val = c_int32()
        return self.dm_sdk.LWGetRgbSensorGain(c_uint64(handle), byref(val)), val.value

    def LWSetRgbSensorGamma(self, handle:int, value:int) -> int:
        """
        Set RGB sensor gamma.

        Args:
            handle (int): Device handle.
            value (int): Gamma value, range: [64, 300].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetRgbSensorGamma(c_uint64(handle), c_int32(value))

    def LWGetRgbSensorGamma(self, handle:int) -> Tuple[int, int]:
        """
        Get RGB sensor gamma.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and gamma value.
        """
        val = c_int32()
        return self.dm_sdk.LWGetRgbSensorGamma(c_uint64(handle), byref(val)), val.value

    def LWSetRgbSensorBrightness(self, handle:int, value:int) -> int:
        """
        Set RGB sensor brightness.

        Args:
            handle (int): Device handle.
            value (int): Brightness, range: [-64, 64].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetRgbSensorBrightness(c_uint64(handle), c_int32(value))

    def LWGetRgbSensorBrightness(self, handle:int) -> Tuple[int, int]:
        """
        Get RGB sensor brightness.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and brightness value.
        """
        val = c_int32()
        return self.dm_sdk.LWGetRgbSensorBrightness(c_uint64(handle), byref(val)), val.value

    def LWSetRgbSensorContrastRatio(self, handle:int, value:int) -> int:
        """
        Set RGB sensor contrast.

        Args:
            handle (int): Device handle.
            value (int): Contrast, range: [0, 95].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetRgbSensorContrastRatio(c_uint64(handle), c_int32(value))

    def LWGetRgbSensorContrastRatio(self, handle:int) -> Tuple[int, int]:
        """
        Get RGB sensor contrast.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and contrast value.
        """
        val = c_int32()
        return self.dm_sdk.LWGetRgbSensorContrastRatio(c_uint64(handle), byref(val)), val.value

    def LWSetNetworkInfo(self, handle:int, type:int, ip:str, netmask:str='255.255.255.0') -> int:
        """
        Set device network configuration.

        Args:
            handle (int): Device handle.
            type (int): IPv4 address type: 0 for DHCP, 1 for static.
            ip (str): IPv4 address.
            netmask (str): Netmask.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        info = LWNetworkInfo(type.to_bytes(1), ip.encode('utf-8'), netmask.encode('utf-8'))
        return self.dm_sdk.LWSetNetworkInfo(c_uint64(handle), info)

    def LWGetNetworkInfo(self, handle:int) -> Tuple[int, NetworkInfo]:
        """
        Get current network configuration.
        Note: IPv4 address type 0 means DHCP, 1 means static.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,NetworkInfo]: Return code and network info.
        """
        info = LWNetworkInfo()
        return self.dm_sdk.LWGetNetworkInfo(c_uint64(handle), byref(info)), NetworkInfo(info)

    def LWSetDeviceNumber(self, handle:int, value:int) -> int:
        """
        Set device number.

        Args:
            handle (int): Device handle.
            value (int): Number, range: [1, 255].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetDeviceNumber(c_uint64(handle), c_int32(value))

    def LWGetDeviceNumber(self, handle:int) -> Tuple[int, int]:
        """
        Get current device number.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and device number.
        """
        val = c_int32()
        return self.dm_sdk.LWGetDeviceNumber(c_uint64(handle), byref(val)), val.value

    def LWSetDepthCompensateValue(self, handle:int, value:int) -> int:
        """
        Set depth compensation value.

        Args:
            handle (int): Device handle.
            value (int): Compensation value, range: [0, 65535].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetDepthCompensateValue(c_uint64(handle), c_int32(value))

    def LWGetDepthCompensateValue(self, handle:int) -> Tuple[int, int]:
        """
        Get current depth compensation value.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and compensation value.
        """
        val = c_int32()
        return self.dm_sdk.LWGetDepthCompensateValue(c_uint64(handle), byref(val)), val.value

    def LWSetHardTriggerFilterParams(self, handle:int, t1:int, t2:int) -> int:
        """
        Set hardware trigger filter parameters. Effective only when trigger mode is "LW_TRIGGER_HARD_FILTER".
        One signal cycle = t1/1000 + t2 milliseconds.

        Args:
            handle (int): Device handle.
            t1 (int): Trigger signal duration in microseconds, range: [1000, 65535].
            t2 (int): Trigger signal interval in milliseconds, range: [50, 65535].

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetHardTriggerFilterParams(c_uint64(handle), c_int32(t1), c_int32(t2))

    def LWGetHardTriggerFilterParams(self, handle:int) -> Tuple[int, TriggerFilterParam]:
        """
        Get current hardware trigger filter parameters.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,TriggerFilterParam]: Return code and filter parameters.
        """
        t1 = c_int32()
        t2 = c_int32()
        return self.dm_sdk.LWGetHardTriggerFilterParams(c_uint64(handle), byref(t1), byref(t2)), TriggerFilterParam(t1.value, t2.value)

    def LWGetResolution(self, handle:int, sensor_type:LWSensorType) -> Tuple[int, tuple]:
        """
        Get sensor resolution.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Sensor type (TOF/RGB).

        Returns:
            Tuple[int,tuple]: Return code and resolution (width, height).
        """
        width = c_int32()
        height = c_int32()
        return self.dm_sdk.LWGetResolution(c_uint64(handle), sensor_type.value, byref(width), byref(height)), (width.value, height.value)

    def LWGetIntrinsicParam(self, handle:int, sensor_type:LWSensorType) -> Tuple[int, IntrinsicParam]:
        """
        Get sensor intrinsic parameters.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Sensor type (TOF/RGB).

        Returns:
            Tuple[int,IntrinsicParam]: Return code and intrinsic parameters.
        """
        param = LWSensorIntrinsicParam()
        return self.dm_sdk.LWGetIntrinsicParam(c_uint64(handle), sensor_type.value, byref(param)), IntrinsicParam(param)

    def LWGetExtrinsicParam(self, handle:int, sensor_type:LWSensorType) -> Tuple[int, ExtrinsicParam]:
        """
        Get camera extrinsic parameters.

        Args:
            handle (int): Device handle.
            sensor_type (LWSensorType): Ignored parameter kept for backward compatibility.

        Returns:
            Tuple[int,ExtrinsicParam]: Return code and extrinsic parameters.
        """
        param = LWSensorExtrinsicParam()
        return self.dm_sdk.LWGetExtrinsicParam(c_uint64(handle), sensor_type.value, byref(param)), ExtrinsicParam(param)
            

    def LWGetIMUExtrinsicParam(self, handle:int) -> Tuple[int, List[float]]:
        """
        Get IMU extrinsic parameters (rotation matrix).

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,List[float]]: Return code and IMU extrinsic rotation matrix.
        """
        param = LWIMUExtrinsicParam()
        return self.dm_sdk.LWGetIMUExtrinsicParam(c_uint64(handle), byref(param)), \
            [[round(param.rotation[0], 6), round(param.rotation[1], 6), round(param.rotation[2], 6)], \
             [round(param.rotation[3], 6), round(param.rotation[4], 6), round(param.rotation[5], 6)], \
             [round(param.rotation[6], 6), round(param.rotation[7], 6), round(param.rotation[8], 6)]]

    def LWGetIMUData(self, handle:int) -> Tuple[int, IMU]:
        """
        Get IMU pose data.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,IMU]: Return code and IMU data.
        """
        param = LWIMUData()
        return self.dm_sdk.LWGetIMUEData(c_uint64(handle), byref(param)), IMU(param)

    def LWGetDeviceSN(self, handle:int) -> Tuple[int, str]:
        """
        Get device serial number (SN).

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,str]: Return code and SN string.
        """
        arr_type = c_char * 16
        SN = arr_type()
        return self.dm_sdk.LWGetDeviceSN(c_uint64(handle), byref(SN), 16), getStrFromBytes(SN.value)

    def LWGetDeviceType(self, handle:int) -> Tuple[int, str]:
        """
        Get device type/model.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,str]: Return code and device type string.
        """
        arr_type = c_char * 16
        pType = arr_type()
        return self.dm_sdk.LWGetDeviceType(c_uint64(handle), byref(pType), 16), getStrFromBytes(pType.value)

    def LWGetTimeStamp(self, handle:int) -> Tuple[int, TimeStamp]:
        """
        Get device system timestamp.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,TimeStamp]: Return code and timestamp.
        """
        t = LWTimeStamp()
        return self.dm_sdk.LWGetTimeStamp(c_uint64(handle), byref(t)), TimeStamp(t)

    def LWGetSDKVersion(self) -> Tuple[int, str]:
        """
        Get the SDK library version.

        Returns:
            Tuple[int,str]: Return code and version string.
        """
        v = LWVersionInfo()
        return self.dm_sdk.LWGetLibVersion(byref(v)), str("{}.{}.{}.{}").format(v.major, v.minor, v.patch, v.reserved)

    def LWGetDeviceVersion(self, handle:int) -> Tuple[int, dict]:
        """
        Get device version information.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,dict]: Return code and version info.
        """
        fv = LWVersionInfo()
        dv = LWVersionInfo()
        return self.dm_sdk.LWGetDeviceVersion(c_uint64(handle), byref(fv), byref(dv)), \
            {'firmware_version':str("{}.{}.{}.{}").format(fv.major, fv.minor, fv.patch, fv.reserved), \
             'driver_version':str("{}.{}.{}.{}").format(dv.major, dv.minor, dv.patch, dv.reserved)}

    def LWGetReturnCodeDescriptor(self, code:int) -> str:
        """
        Get description string for a return code.

        Args:
            code (int): Return code.

        Returns:
            str: Description string.
        """
        self.dm_sdk.LWGetReturnCodeDescriptor.restype = c_char_p
        return getStrFromBytes(self.dm_sdk.LWGetReturnCodeDescriptor(code))
 
    def LWGetFrameReady(self, handle:int) -> int:
        """
        Capture one frame from the device stream for subsequent LWGetFrame handling.

        Args:
            handle (int): Device handle.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWGetFrameReady(c_uint64(handle))

    def LWGetFrame(self, handle:int, data_type:LWFrameType) -> Tuple[int, LWFrameData]:
        """
        Get a frame of the specified type.
        Note: LWGetFrameReady must be called successfully before calling this.

        Args:
            handle (int): Device handle.
            data_type (LWFrameType): Frame type to get.

        Returns:
            Tuple[int,LWFrameData]: Return code and frame data.
        """
        frame = LWFrameData()
        frame.frameType = LWFrameType.LW_TYPE_UNDEFINED.value
        return self.dm_sdk.LWGetFrame(c_uint64(handle), byref(frame), data_type.value), frame
    
    def LWGetDataFromFrame(self, frame:LWFrameData) -> ParsingData:
        """
        Convert a C "LWFrameData" struct into Python-native types (ParsingData).

        Args:
            frame (LWFrameData): Frame data.

        Returns:
            ParsingData: Parsed data or None if undefined.
        """
        if LWFrameType(frame.frameType) is LWFrameType.LW_TYPE_UNDEFINED:
            return None
        return ParsingData(frame)

    def LWIMURotatePointCloud(self, frame:LWFrameData) -> Tuple[int, LWFrameData, List[float]]:
        """
        Rotate the point cloud according to IMU pose and output the rotation matrix.
        Note: "frame" must be a frame successfully obtained from LWGetFrame.

        Args:
            frame (LWFrameData): Frame data.

        Returns:
            Tuple[int,LWFrameData,List[float]]: Return code, frame and rotation matrix.
        """
        arr_type = c_float * 9
        pMatrix = arr_type()
        return self.dm_sdk.LWIMURotatePointCloud(byref(frame), byref(pMatrix)), \
            frame, \
            [[round(pMatrix[0], 6), round(pMatrix[1], 6), round(pMatrix[2], 6)], \
             [round(pMatrix[3], 6), round(pMatrix[4], 6), round(pMatrix[5], 6)], \
             [round(pMatrix[6], 6), round(pMatrix[7], 6), round(pMatrix[8], 6)]]

    def LWSavePointCloudAsPCDFile(self, filename:str, frame:LWFrameData, binary_mode:bool=False) -> int:
        """
        Save point cloud data as a PCD file.
        Note: "frame" must be a frame successfully obtained from LWGetFrame.

        Args:
            filename (str): File name, e.g. "D:/data/0001.pcd".
            frame (LWFrameData): Frame data.
            binary_mode (bool, optional): If True save in binary, otherwise ASCII.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSavePointCloudAsPCDFile(c_char_p(filename.encode('utf-8')), byref(frame), c_bool(binary_mode))

    def LWSavePointCloudAsPLYFile(self, filename:str, frame:LWFrameData, binary_mode:bool=False) -> int:
        """
        Save point cloud data as a PLY file.
        Note: "frame" must be a frame successfully obtained from LWGetFrame.

        Args:
            filename (str): File name, e.g. "D:/data/0001.ply".
            frame (LWFrameData): Frame data.
            binary_mode (bool, optional): If True save in binary, otherwise ASCII.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSavePointCloudAsPLYFile(c_char_p(filename.encode('utf-8')), byref(frame), c_bool(binary_mode))

    def LWSaveDataAsCSVFile(self, filename:str, frame:LWFrameData) -> int:
        """
        Save frame data as a CSV file.
        Note: "frame" must be a frame successfully obtained from LWGetFrame.

        Args:
            filename (str): File name, e.g. "D:/data/0001.csv".
            frame (LWFrameData): Frame data.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSaveDataAsCSVFile(c_char_p(filename.encode('utf-8')), byref(frame))

    def LWSaveRgbAsImageFile(self, filename:str, frame:LWFrameData) -> int:
        """
        Save RGB data as an image file.
        Note: "frame" must be a frame successfully obtained from LWGetFrame.

        Args:
            filename (str): File name, e.g. "D:/data/0001.bmp".
            frame (LWFrameData): Frame data.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSaveRgbAsImageFile(c_char_p(filename.encode('utf-8')), byref(frame))
    
    def LWUpdateFirmware(self, handle:int, filename:str) -> int:
        """
        Update device firmware.
        Note: After successful update the device will reboot; if reboot fails, a power cycle may be required.

        Args:
            handle (int): Device handle.
            filename (str): Firmware file path.
        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """        
        return self.dm_sdk.LWUpdateFirmware(c_uint64(handle), c_char_p(filename.encode('utf-8')))
    
    def LWUpdateFirmware1(self, deviceIP:str, filename:str) -> int:
        """
        Update device firmware without opening the device.
        Note: After successful update the device will reboot; if reboot fails, a power cycle may be required.

        Args:
            deviceIP (str): Device IP.
            filename (str): Firmware file path.
        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """        
        return self.dm_sdk.LWUpdateFirmware1(c_char_p(deviceIP.encode('utf-8')), c_char_p(filename.encode('utf-8')))
    
    def LWSetOutputDO(self, handle:int, channel:int, value:int) -> int:
        """
        Set digital output (DO) level.

        Args:
            handle (int): Device handle.
            channel (int): Channel number starting from 1 (1->DO1, 2->DO2, ...).
            value (int): Level, 1 for high, 0 for low.
        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """        
        return self.dm_sdk.LWSetOutputDO(c_uint64(handle), c_int32(channel), c_int32(value))
    
    def LWGetOutputDO(self, handle:int, channel:int) -> Tuple[int, int]:
        """
        Get digital output (DO) level.

        Args:
            handle (int): Device handle.
            channel (int): Channel number starting from 1 (1->DO1, 2->DO2, ...).
        Returns:
            Tuple[int,int]: Return code and level (1 high, 0 low).
        """        
        val = c_int32()
        return self.dm_sdk.LWGetOutputDO(c_uint64(handle), c_int32(channel), byref(val)), val.value

    def LWRegisterNetworkMonitoringCallback(self, callback:Callable[[int, str, object], None], userdata:c_void_p=c_void_p()) -> int:
        """
        Register a callback for network monitoring. This callback is invoked when the SDK loses network connection to a device.
        Note: `userdata` must be a `c_void_p` object.

        Args:
            callback (Callable[[int, str, object], None]): Callback function.
            userdata (c_void_p, optional): User data, default empty.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        fty = CFUNCTYPE(None, c_uint64, c_char_p, c_void_p)
        gCallbackFuncList.insert(0, fty(callback))
        gUserDataList.insert(0, userdata)
        return self.dm_sdk.LWRegisterNetworkMonitoringCallback(gCallbackFuncList[0], gUserDataList[0])

    def LWRegisterFrameReadyCallback(self, callback:Callable[[int, object], None], userdata:c_void_p=c_void_p()) -> int:
        """
        Register a callback that is called when new frame data is available.
        Note: `userdata` must be a `c_void_p` object.

        Args:
            callback (Callable[[int, object], None]): Callback function.
            userdata (c_void_p, optional): User data, default empty.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        fty = CFUNCTYPE(None, c_uint64, c_void_p)
        gCallbackFuncList.insert(1, fty(callback))
        gUserDataList.insert(1, userdata)
        return self.dm_sdk.LWRegisterFrameReadyCallback(gCallbackFuncList[1], gUserDataList[1])
    

#************************************ Additional module --- Pallet Identification ************************************

    def LWHasPalletIdentifyModule(self, handle:int) -> Tuple[int, bool]:
        """
        Check whether the device supports pallet identification.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,bool]: Return code and boolean flag.
        """
        value = c_bool(False)
        return self.dm_sdk.LWHasPalletIdentifyModule(c_uint64(handle), byref(value)), value.value
    
    def LWUploadRKNNFile(self, handle:int, filename:str) -> int:
        """
        Upload a pallet identification model file (.rknn).

        Args:
            handle (int): Device handle.
            filename (str): Full file path.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWUploadRKNNFile(c_uint64(handle), c_char_p(filename.encode('utf-8')))
    
    def LWSetPalletConfigureFile(self, handle:int, filename:str) -> int:
        """
        Set the pallet identification configuration file (JSON format).

        Args:
            handle (int): Device handle.
            filename (str): Full file path.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetPalletConfigureFile(c_uint64(handle), c_char_p(filename.encode('utf-8')))

    def LWSetPalletConfigureFileFromBuffer(self, handle:int, content:str) -> int:
        """
        Set pallet identification configuration from a JSON string buffer.

        Args:
            handle (int): Device handle.
            content (str): Configuration content.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetPalletConfigureFileFromBuffer(c_uint64(handle), c_char_p(content.encode('utf-8')), len(content))
    
    def LWGetPalletConfigureFile(self, handle:int, filename:str) -> int:
        """
        Save the pallet identification configuration to the specified file (JSON format).

        Args:
            handle (int): Device handle.
            filename (str): Full file path.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWGetPalletConfigureFile(c_uint64(handle), c_char_p(filename.encode('utf-8')))
    
    def LWGetPalletConfigureFileToBuffer(self, handle:int) -> Tuple[int, str]:
        """
        Get the pallet identification configuration as a string.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,str]: Return code and configuration content.
        """
        arr_type = c_char * 65535
        content = arr_type()
        return self.dm_sdk.LWGetPalletConfigureFileToBuffer(c_uint64(handle), byref(content), 65535), getStrFromBytes(content.value)

    def LWSetPalletIdentifyType(self, handle:int, type:str) -> int:
        """
        Set the current pallet type to identify (the top-level key in the config file).

        Args:
            handle (int): Device handle.
            type (str): Pallet type.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetPalletIdentifyType(c_uint64(handle), c_char_p(type.encode('utf-8')))
    
    def LWGetPalletIdentifyType(self, handle:int) -> Tuple[int, str]:
        """
        Get the current pallet type being identified.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,str]: Return code and type string.
        """
        arr_type = c_char * 32
        type = arr_type()
        return self.dm_sdk.LWGetPalletIdentifyType(c_uint64(handle), byref(type), 32), getStrFromBytes(type.value)
    
    def LWSetPalletIdentifyEnable(self, handle:int, enable:bool) -> int:
        """
        Enable or disable pallet identification.

        Args:
            handle (int): Device handle.
            enable (bool): Enable flag.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetPalletIdentifyEnable(c_uint64(handle), c_bool(enable))
    
    def LWGetPalletIdentifyEnable(self, handle:int) -> Tuple[int, bool]:
        """
        Get pallet identification enable flag.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,bool]: Return code and enable flag.
        """
        enable = c_bool()
        return self.dm_sdk.LWGetPalletIdentifyEnable(c_uint64(handle), byref(enable)), enable.value

    def LWSetTRSDsimilarMax(self, handle:int, value:float) -> int:
        """
        Set the matching similarity threshold for pallet identification.

        Args:
            handle (int): Device handle.
            value (float): Threshold in [0,1], default 0.65.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetTRSDsimilarMax(c_uint64(handle), c_float(value))
    
    def LWGetTRSDsimilarMax(self, handle:int) -> Tuple[int, float]:
        """
        Get the matching similarity threshold for pallet identification.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,float]: Return code and threshold.
        """
        value = c_float()
        return self.dm_sdk.LWGetTRSDsimilarMax(c_uint64(handle), byref(value)), round(value.value, 2)
    
    def LWSetTRSDpstMax(self, handle:int, value:float) -> int:
        """
        Set the matching overlap threshold for pallet identification.

        Args:
            handle (int): Device handle.
            value (float): Threshold in [0,1], default 0.8.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetTRSDpstMax(c_uint64(handle), c_float(value))
    
    def LWGetTRSDpstMax(self, handle:int) -> Tuple[int, float]:
        """
        Get the matching overlap threshold for pallet identification.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,float]: Return code and threshold.
        """
        value = c_float()
        return self.dm_sdk.LWGetTRSDpstMax(c_uint64(handle), byref(value)), round(value.value, 2)
    
    def LWSetCutHeight(self, handle:int, value:int) -> int:
        """
        Set the cut height for pallet identification.

        Args:
            handle (int): Device handle.
            value (int): Cut height.

        Returns:
            int: Return code. See the "LWReturnCode" enum.
        """
        return self.dm_sdk.LWSetCutHeight(c_uint64(handle), c_int32(value))
    
    def LWGetCutHeight(self, handle:int) -> Tuple[int, int]:
        """
        Get the cut height for pallet identification.

        Args:
            handle (int): Device handle.

        Returns:
            Tuple[int,int]: Return code and cut height.
        """
        value = c_int32()
        return self.dm_sdk.LWGetCutHeight(c_uint64(handle), byref(value)), value.value


    # Internal use only *****************************************************************************************
    def LWSendFile(self, handle:int, filename:str, file_type:LWFileType) -> int:
        """
        Send a file to the device.
        :param handle: Device handle.
        :param filename: Full file path.
        :param file_type: File type.
        :return: Return code.
        """
        return self.dm_sdk.LWSendFile(c_uint64(handle), c_char_p(filename.encode('utf-8')), file_type.value)

    def LWSetDeviceSN(self, handle:int, sn:str) -> int:
        """
        Set device SN.
        :param handle: Device handle.
        :param sn: SN string.
        :return: Return code.
        """
        return self.dm_sdk.LWSetDeviceSN(c_uint64(handle), c_char_p(sn.encode('utf-8')), len(sn))

    def LWSendOperateCommand(self, handle:int, command:str) -> int:
        """
        Send a command string to be executed on the device OS.
        :param handle: Device handle.
        :param command: Command string (e.g. remove file: rm /etc/test.txt).
        :return: Return code.
        """
        return self.dm_sdk.LWSendOperateCommand(c_uint64(handle), c_char_p(command.encode('utf-8')), len(command))

    def LWSetDRNU(self, handle:int, enable:bool) -> int:
        """
        Set DRNU enable flag.
        :param handle: Device handle.
        :param enable: Enable flag.
        :return: Return code.
        """
        return self.dm_sdk.LWSetDRNU(c_uint64(handle), c_bool(enable))

    def LWSetBinningMode(self, handle:int, mode:LWBinningMode) -> int:
        """
        Set device binning mode.
        :param handle: Device handle.
        :param mode: Mode.
        :return: Return code.
        """
        return self.dm_sdk.LWSetBinningMode(c_uint64(handle), mode.value)

    def LWSetDistortionCalibration(self, handle:int, enable:bool) -> int:
        """
        Set distortion calibration enable flag.
        :param handle: Device handle.
        :param enable: Enable flag.
        :return: Return code.
        """
        return self.dm_sdk.LWSetDistortionCalibration(c_uint64(handle), c_bool(enable))

    def LWSetTemperatureCompensation(self, handle:int, enable:bool) -> int:
        """
        Set temperature compensation enable flag.
        :param handle: Device handle.
        :param enable: Enable flag.
        :return: Return code.
        """
        return self.dm_sdk.LWSetTemperatureCompensation(c_uint64(handle), c_bool(enable))

    def LWSetIntrinsicParam(self, handle:int, sensor_type:LWSensorType, param:LWSensorIntrinsicParam) -> int:
        """
        Set camera intrinsic parameters.
        :param handle: Device handle.
        :param sensor_type: Camera type.
        :param param: Intrinsic parameters.
        :return: Return code.
        """
        return self.dm_sdk.LWSetIntrinsicParam(c_uint64(handle), sensor_type.value, param)

    def LWSetExtrinsicParam(self, handle:int, sensor_type:LWSensorType, param:LWSensorExtrinsicParam) -> int:
        """
        Set camera extrinsic parameters.
        :param handle: Device handle.
        :param sensor_type: Camera type.
        :param param: Extrinsic parameters.
        :return: Return code.
        """
        return self.dm_sdk.LWSetExtrinsicParam(c_uint64(handle), sensor_type.value, param)

    def LWSetIMUExtrinsicParam(self, handle:int, sensor_type:LWSensorType, param:LWIMUExtrinsicParam) -> int:
        """
        Set IMU extrinsic parameters.
        :param handle: Device handle.
        :param sensor_type: Camera type.
        :param param: Extrinsic parameters.
        :return: Return code.
        """
        return self.dm_sdk.LWSetIMUExtrinsicParam(c_uint64(handle), sensor_type.value, param)

    def LWSetTemperatureParams(self, handle:int, param:LWTemperatureParams) -> int:
        """
        Set device temperature compensation parameters.
        :param handle: Device handle.
        :param param: Compensation parameters.
        :return: Return code.
        """
        return self.dm_sdk.LWSetTemperatureParams(c_uint64(handle), param)

    def LWSetLaserWorkFrequency(self, handle:int, value:list) -> int:
        """
        Set device laser working frequency.
        :param handle: Device handle.
        :param value: Frequency values (high, low).
        :return: Return code.
        """
        arr_type = c_uint8 * 2
        pValue = arr_type()
        pValue[0] = value[0]
        pValue[1] = value[1]
        return self.dm_sdk.LWSetLaserWorkFrequency(c_uint64(handle), byref(pValue), 2)

    def LWSetDataAlignEnable(self, handle:int, enable:bool) -> int:
        """
        Enable or disable TOF and RGB data alignment.
        :param handle: Device handle.
        :param enable: Enable flag.
        :return: Return code.
        """
        return self.dm_sdk.LWSetDataAlignEnable(c_uint64(handle), c_bool(enable))

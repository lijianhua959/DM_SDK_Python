from ctypes import *
from enum import Enum


class LWReturnCode(Enum):
    LW_RETURN_OK                    = 0x00 # Success.
    LW_RETURN_COMMAND_UNDEFINED     = 0x03 # Command undefined.
    LW_RETURN_COMMAND_ERROR         = 0x04 # Command structure error.
    LW_RETURN_ARG_OUT_OF_RANGE      = 0x05 # Argument out of range.
    LW_RETURN_FILE_LENGTH_ERROR     = 0x06 # File size does not match actual transferred size.
    LW_RETURN_FILE_MD5_ERROR        = 0x07 # File MD5 checksum failed.
    LW_RETURN_ACTION_INVALID        = 0x08 # Invalid action: calibration already exists, cancel first.
    LW_RETURN_REGION_INVALID        = 0x0b # Security calibration region invalid: too few valid points; choose a better region.
    LW_RETURN_AJSON_FORMAT_ERROR    = 0x0c # Security JSON configuration format error.
    LW_RETURN_AJSON_KEY_ERROR       = 0x0d # Security JSON configuration key value type/count mismatch.
    LW_RETURN_AJSON_VALUE_ERROR     = 0x0e # Security JSON configuration key value out of range.
    LW_RETURN_AJSON_LOSS_ERROR      = 0x0f # Security JSON configuration missing keys/values.
    LW_RETURN_AJSON_PORJ_ERROR      = 0x10 # Security JSON configuration project name error.
    LW_RETURN_AJSON_VERSION_ERROR   = 0x11 # Security JSON configuration version unsupported by firmware.
    LW_RETURN_AJSON_KEY_NAME_ERROR  = 0x12 # Security JSON configuration key name error.
    LW_RETURN_TIMEOUT               = 0x20 # Operation timeout.
    LW_RETURN_NETWORK_ERROR         = 0x21 # Network error; call "LWGetReturnCodeDescriptor" for details.
    LW_RETURN_UNINITIALIZED         = 0x22 # SDK resources not initialized (call "LWInitializeResources").
    LW_RETURN_UNOPENED              = 0x23 # Device not opened (call "LWOpenDevice").
    LW_RETURN_HANDLE_MISMATCH       = 0x24 # Invalid device handle; ensure it comes from "LWFindDevices".
    LW_RETURN_FILE_OPEN_ERROR       = 0x25 # Failed to open file.
    LW_RETURN_NOT_SUPPORTED         = 0x26 # Function not supported by this device.
    LW_RETURN_VERSION_ERROR         = 0x27 # Protocol version mismatch.
    LW_RETURN_OUT_OF_MEMORY         = 0x28 # Provided data buffer too small.
    LW_RETURN_TYPE_NOT_EXIST        = 0x29 # Type error: type does not exist or is not supported.
    LW_RETURN_TYPE_INPUT_ERROR      = 0x2a # Data type error: provide correct data type (e.g., "LWSavePointCloudAsPCDFile" requires point cloud data).
    LW_RETURN_THREAD_QUIT_TIMEOUT   = 0x2b # Thread quit timeout.
    LW_RETURN_DATA_TYPE_MISMATCH    = 0x2c # Cannot get this data type; set correct data receive type.
    LW_RETURN_DATA_NOT_UPDATED      = 0x2d # Data buffer not updated; call "LWGetFrameReady" before getting frame.
    LW_RETURN_FILE_NOT_EXIST        = 0x2e # File does not exist.
    LW_RETURN_DATA_SIZE_ERROR       = 0x2f # Input data size mismatch.
    LW_RETURN_FIRMWARE_UPDATE_FAIL  = 0x30 # Firmware update failed.
    LW_RETURN_INDEX_NOT_EXIST       = 0x31 # Index does not exist; provide correct index.
    LW_RETURN_CUSTOM_ERROR          = 0xfa # Custom error; call "LWGetReturnCodeDescriptor" for details.
    LW_RETURN_UNDEFINED_ERROR       = 0xff # Undefined error.



class LWPalletErrorCode(Enum):
    LW_NO_ERROR             =  1 # Recognition success.
    LW_NOT_FOUND_ARG_SET    = -1 # Pallet algorithm parameter set not found.
    LW_NOT_FOUND_MODEL      = -2 # Pallet algorithm model not found.
    LW_NOT_FOUND_ARG_FILE   = -3 # JSON file for pallet algorithm parameter set not found.
    LW_BUSY                 = -4 # Algorithm is running; try again later.
    LW_TIMEOUT              = -5 # Timeout.
    LW_UNINITIALIZED        = -6 # Not initialized.
    LW_ARG_MISMATCH         = -7 # Argument mismatch.
    LW_ARG_REWORK           = -8 # Parameters changed; current recognition result not output.
    LW_UNRECOGNIZED         = -9 # Model did not recognize a pallet.


class LWFrameType(Enum):
    LW_TYPE_UNDEFINED       = 0B000000000 # Type undefined.
    LW_DEPTH_FRAME          = 0B000000001 # Depth data (unit: millimeters).
    LW_AMPLITUDE_FRAME      = 0B000000010 # Amplitude data.
    LW_IR_FRAME             = 0B000000100 # IR data.
    LW_POINTCLOUD_FRAME     = 0B000001000 # Point cloud (z is depth value).
    LW_RGB_FRAME            = 0B000010000 # RGB data.
    LW_RGB_TO_DEPTH_FRAME   = 0B000100000 # RGB mapped to depth resolution (aligned to depth resolution).
    LW_DEPTH_TO_RGB_FRAME   = 0B001000000 # Depth mapped to RGB resolution (aligned to RGB resolution).
    LW_IR_TO_RGB_FRAME      = 0B100000000 # IR mapped to RGB resolution (aligned to RGB resolution).
    LW_D2R_POINTCLOUD_FRAME = 0B010000000 # Point cloud from depth mapped to RGB (aligned to RGB pixel count; z is depth).


class LWPixelFormat(Enum):
    LW_PIXEL_FORMAT_UCHAR       = 0x00 # Per-pixel unsigned char.
    LW_PIXEL_FORMAT_USHORT      = 0x01 # Per-pixel unsigned short.
    LW_PIXEL_FORMAT_RGB888      = 0x02 # Per-pixel 3-channel unsigned char (see LWRGB888Pixel).
    LW_PIXEL_FORMAT_VECTOR3F    = 0x03 # Per-pixel 3-channel float (see LWVector3f).


class LWDataRecvType(Enum):
    LW_IR_RTY                   = 0x04 # Device sends IR only.
    LW_DEPTH_AMPLITUDE_RGB_RTY  = 0x05 # Device sends Depth+Amplitude+RGB (point cloud can be derived from depth).
    LW_RGB_RTY                  = 0x06 # Device sends RGB only.
    LW_DEPTH_IR_RTY             = 0x07 # Device sends Depth+IR (point cloud can be derived from depth).
    LW_POINTCLOUD_IR_RTY        = 0x08 # Device sends PointCloud+IR.
    LW_DEPTH_RGB_RTY            = 0x09 # Device sends Depth+RGB (point cloud can be derived from depth).
    LW_DEPTH_IR_RGB_RTY         = 0x0C # Device sends Depth+IR+RGB (point cloud can be derived from depth).
    LW_POINTCLOUD_DEPTH_IR_RTY  = 0x0B # Device sends PointCloud+Depth+IR (specific version - special project).


class LWSensorType(Enum):
    LW_TOF_SENSOR = 0x01 # TOF sensor.
    LW_RGB_SENSOR = 0x02 # RGB sensor.


class LWExposureMode(Enum):
    LW_EXPOSURE_AUTO    = 0x00 # Auto exposure: device adjusts exposure automatically.
    LW_EXPOSURE_MANUAL  = 0x01 # Manual exposure: use set exposure times, no auto-adjust.


class LWHDRMode(Enum):
    LW_DFN_NOT_HDR  = 0x00 # Dual-frequency non-HDR: for long-range, non-HDR scenes. Use 1 exposure (e.g., 1000) or default. Max FPS ~28.
    LW_SFN_HDR      = 0x01 # Single-frequency HDR (normal): for close-range HDR scenes. Use 3 exposures (high, mid, low), e.g., 1000,150,20. Max FPS ~18.
    LW_DFN_HDR      = 0x02 # Dual-frequency HDR (normal): for long-range HDR scenes. Use 3 exposures. Max FPS ~9.
    LW_SFN_HP_HDR   = 0x03 # Single-frequency high-precision HDR: for static close-range HDR; improves distance accuracy. Use 3 exposures. Max FPS ~9.
    LW_DFN_HP_HDR   = 0x04 # Dual-frequency high-precision HDR: for static long-range HDR; improves distance accuracy. Use 3 exposures. Max FPS ~5.
    LW_SFN_NOT_HDR  = 0xF1 # Single-frequency non-HDR: for close-range, non-HDR scenes. Single exposure mode. Max FPS ~56.


class LWTriggerMode(Enum):
    LW_TRIGGER_ACTIVE       = 0x00 # Active (continuous) mode: when stream is started device sends data at set FPS.
    LW_TRIGGER_SOFT         = 0x01 # Soft trigger: when stream is started, each call to "LWSoftTrigger" causes a frame to be sent. Set FPS to max or at least not lower than trigger rate.
    LW_TRIGGER_HARD         = 0x02 # Hard trigger: when stream is started, each external signal causes a frame to be sent. Set FPS to max or at least not lower than trigger rate.
    LW_TRIGGER_HARD_FILTER  = 0x03 # Hard trigger with filter (signal duration and interval). Frames are sent according to filter params. Set FPS to max or at least not lower than trigger rate.



class LWDeviceInfo(Structure):
    _fields_ = [("handle", c_uint64),
                ("sn", c_char * 32),
                ("type", c_char * 32),
                ("ip", c_char * 32),
                ("local_ip", c_char * 32)]
    

class LWFilterParam(Structure):
    _fields_ = [("enable", c_bool),
                ("threshold", c_int32),
                ("k1", c_int32),
                ("k2", c_int32)]


class LWNetworkInfo(Structure):
    _fields_ = [("type", c_char),
                ("ip", c_char * 32),
                ("netmask", c_char * 32),
                ("gateway", c_char * 32),
                ("mac", c_char * 32),
                ("reserved", c_char * 96)]


class LWVersionInfo(Structure):
    _fields_ = [("major", c_int32),
                ("minor", c_int32),
                ("patch", c_int32),
                ("reserved", c_int32)]


class LWTemperature(Structure):
    _fields_ = [("laser1", c_float),
                ("laser2", c_float),
                ("chip", c_float)]


class LWTimeStamp(Structure):
    _fields_ = [("tv_sec", c_int64),
                ("tv_usec", c_int64)]


class LWSensorIntrinsicParam(Structure):
    _fields_ = [("fx", c_float),
                ("fy", c_float),
                ("cx", c_float),
                ("cy", c_float),
                ("k1", c_float),
                ("k2", c_float),
                ("k3", c_float),
                ("p1", c_float),
                ("p2", c_float)]


class LWSensorExtrinsicParam(Structure):
    _fields_ = [("rotation", c_float * 9),
                ("translation", c_float * 3)]


class LWIMUExtrinsicParam(Structure):
    _fields_ = [("rotation", c_float * 9)]


class LWIMUData(Structure):
    _fields_ = [("xAxisACC", c_float),
                ("yAxisACC", c_float),
                ("zAxisACC", c_float),
                ("xAxisGyro", c_float),
                ("yAxisGyro", c_float),
                ("zAxisGyro", c_float),
                ("yawAngle", c_float),
                ("rollAngle", c_float),
                ("pitchAngle", c_float)]


class LWPalletAreaData(Structure):
    _fields_ = [("x", c_int32),
                ("y", c_int32),
                ("w", c_int32),
                ("h", c_int32),
                ("conf", c_float)]


class LWPalletPoseData(Structure):
    _fields_ = [("x", c_float),
                ("y", c_float),
                ("z", c_float),
                ("rx", c_float),
                ("ry", c_float),
                ("rz", c_float),
                ("cx", c_float),
                ("cy", c_float),
                ("box", LWPalletAreaData)]


class LWVector3f(Structure):
    _fields_ = [("x", c_float),
                ("y", c_float),
                ("z", c_float)]


class LWRGB888Pixel(Structure):
    _fields_ = [("r", c_uint8),
                ("g", c_uint8),
                ("b", c_uint8)]


class LWVariant(Structure):
    _fields_ = [("calMode", c_int32),
                ("eParam", LWIMUExtrinsicParam),
                ("imuData", LWIMUData),
                ("identifyEnable", c_bool),
                ("identifyNumber", c_int32),
                ("errorCode", c_int32),
                ("poseData", LWPalletPoseData * 20)]


class LWFrameData(Structure):
    _fields_ = [("width", c_uint16),
                ("height", c_uint16),
                ("frameIndex", c_int32),
                ("bufferSize", c_int32),
                ("elemSize", c_uint32),
                ("total", c_int32),
                ("frameType", c_int32),
                ("pixelFormat", c_int32),
                ("temperature", LWTemperature),
                ("timestamp", LWTimeStamp),
                ("pFrameData", POINTER(c_uint8)),
                ("pVariant", POINTER(LWVariant))]


# Internal use only

class LWFileType(Enum):
    LW_DRNU_HIGH        = 0x00 # High-frequency DRNU calibration file.
    LW_DRNU_LOW         = 0x01 # Low-frequency DRNU calibration file.
    LW_BENDING_LUT      = 0x02 # Bending calibration file.
    LW_DISTORTION_LUT   = 0x03 # Distortion calibration file.
    LW_OFFSET_COMP      = 0x04 # Flatness compensation file.
    LW_PALLET_ARG       = 0x05 # Pallet parameter file.

    LW_SECURITY_ARG         = 0x06 # Security protection region parameter file.
    LW_SECURITY_PR_ARG      = 0x07 # Security perspective region parameter file.
    LW_SECURITY_PR_MAT_ARG  = 0x08 # Security perspective matrix parameter file.
    LW_SECURITY_CALIB       = 0x09 # Security calibration file.

    LW_SECURITY_LOG         = 0xA1 # Security log file.

    LW_OTHER                = 0xf0 # Other custom file.



class LWBinningMode(Enum):
    LW_1X1BINNING = 0x00
    LW_2X2BINNING = 0x01
    LW_4X4BINNING = 0x02


class LWTemperatureParams(Structure):
    _fields_ = [("coef1", c_double),
                ("coef2", c_double),
                ("temp1", c_double),
                ("temp2", c_double)]

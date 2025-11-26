# This is a sample Python script.
import LW_DM_Api
from LW_DM_Type import *
import cv2
from datetime import datetime


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def networkAbnormalCallback(handle, error, userdata):
    """
    Network anomaly detection callback function.
    :param handle: Device handle.
    :param error: Error message.
    :param userdata: User data.
    :return: None
    """
    print("networkAbnormalCallback: ", handle, error.decode('gbk'))


def frameReadyCallback(handle, userdata):
    """
    Data frame ready state detection callback function.
    :param handle: Device handle.
    :param userdata: User data.
    :return: None
    """
    print("frameReadyCallback: ", handle)



# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    # 实例化相机对象并加载动态库。
    # camera = LW_DM_Api.LWDM3DCamera("C:/Users/12267/Desktop/DATA/SDK/DM/dm_c_sdk.dll")
    camera = LW_DM_Api.LWDM3DCamera("D:/A_ProjectVS/DM_SDK_C/out/build/x64-Release/dm_c_sdk.dll")

    # 检索库的版本。
    ret, val = camera.LWGetSDKVersion()
    if ret != 0:
        print("LWGetSDKVersion: ", camera.LWGetReturnCodeDescriptor(ret))
    print("SDK版本: ", val)

    # 注册网络检测回调函数
    ret = camera.LWRegisterNetworkMonitoringCallback(networkAbnormalCallback)
    if ret != 0:
        print("LWRegisterNetworkMonitoringCallback: ", camera.LWGetReturnCodeDescriptor(ret))

    # # 注册新数据检测回调函数
    # ret = camera.LWRegisterFrameReadyCallback(frameReadyCallback)
    # if ret != 0:
    #     print("LWRegisterFrameReadyCallback: ", camera.LWGetReturnCodeDescriptor(ret))

    # 查找设备
    ret, infoList = camera.LWGetDeviceInfoList()
    if ret != 0:
        print("LWFindDevices: ", camera.LWGetReturnCodeDescriptor(ret))

    # 打印查找到的设备描述符
    if not infoList:
            print("No device found!!!")
            exit(0)
    else:
        for item in infoList:
            print(item)

    handle = infoList[0].handle

    # 打开设备
    ret = camera.LWOpenDevice(handle)
    if ret != 0:
        print("LWOpenDevice: ", camera.LWGetReturnCodeDescriptor(ret))
        exit(0)

    # 获取设备版本
    ret, val = camera.LWGetDeviceVersion(handle)
    if ret != 0:
        print("LWGetDeviceVersion: ", camera.LWGetReturnCodeDescriptor(ret))
    print("设备版本信息", val)

    # # 获取置信度滤波
    # ret, val = camera.LWGetConfidenceFilterParams(handle)
    # if ret != 0:
    #     print("LWGetConfidenceFilterParams: ", camera.LWGetReturnCodeDescriptor(ret))
    # print("置信度滤波", val)

    # # 设置置信度滤波
    # ret = camera.LWSetConfidenceFilterParams(handle, True, 15)
    # if ret != 0:
    #     print("LWSetConfidenceFilterParams: ", camera.LWGetReturnCodeDescriptor(ret))

    # # 获取HDR模式
    # ret, val = camera.LWGetHDRMode(handle)
    # if ret != 0:
    #     print("LWSetHDRMode: ", camera.LWGetReturnCodeDescriptor(ret))
    # print('HDR模式', val)

    # # 设置HDR模式
    # ret = camera.LWSetHDRMode(handle, LWHDRMode.LW_DFN_NOT_HDR)
    # if ret != 0:
    #     print("LWSetHDRMode: ", camera.LWGetReturnCodeDescriptor(ret))

    # # 获取曝光时间
    # ret, val = camera.LWGetExposureTime(handle, LWSensorType.LW_TOF_SENSOR)
    # if ret != 0:
    #     print("LWGetExposureTime: ", camera.LWGetReturnCodeDescriptor(ret))
    # print("曝光时间", val)

    # # 设置曝光时间
    # ret = camera.LWSetExposureTime(handle, LWSensorType.LW_TOF_SENSOR, [1000, 150, 20])
    # if ret != 0:
    #     print("LWSetExposureTime: ", camera.LWGetReturnCodeDescriptor(ret))

    # # 开启RGB到深度的映射
    # ret = camera.LWSetTransformRgbToDepthEnable(handle, True)
    # if ret != 0:
    #     print("LWSetTransformRgbToDepthEnable: ", camera.LWGetReturnCodeDescriptor(ret))
    
    # # 开启深度到RGB的映射
    # ret = camera.LWSetTransformDepthToRgbEnable(handle, True)
    # if ret != 0:
    #     print("LWSetTransformDepthToRgbEnable: ", camera.LWGetReturnCodeDescriptor(ret))

    # 设置网络配置
    # ret = camera.LWSetNetworkInfo(handle, 1, '192.168.1.200', '255.255.255.0')
    # if ret != 0:
    #     print("LWSetNetworkInfo: ", camera.LWGetReturnCodeDescriptor(ret))

    # 获取网络配置
    ret, val = camera.LWGetNetworkInfo(handle)
    if ret != 0:
        print("LWGetNetworkInfo: ", camera.LWGetReturnCodeDescriptor(ret))
    print("网络配置", val)

    # 获取设备系统时间
    ret, val = camera.LWGetTimeStamp(handle)
    if ret != 0:
        print("LWGetTimeStamp: ", camera.LWGetReturnCodeDescriptor(ret))
    print("设备系统时间", val)

    # # 设置触发模式
    # ret = camera.LWSetTriggerMode(handle, LWTriggerMode.LW_TRIGGER_ACTIVE)
    # if ret != 0:
    #     print("LWSetTriggerMode: ", camera.LWGetReturnCodeDescriptor(ret))

    # 获取内参
    ret, val = camera.LWGetIntrinsicParam(handle, LWSensorType.LW_TOF_SENSOR)
    if ret != 0:
        print("LWGetIntrinsicParam: ", camera.LWGetReturnCodeDescriptor(ret))
    print("内参", val)

    # 获取外参
    ret, val = camera.LWGetExtrinsicParam(handle, LWSensorType.LW_RGB_SENSOR)
    if ret != 0:
        print("LWGetExtrinsicParam: ", camera.LWGetReturnCodeDescriptor(ret))
    print("外参", val)

    # 设置数据接收类型
    ret = camera.LWSetDataReceiveType(handle, LWDataRecvType.LW_RGB_RTY)
    if ret != 0:
        print("LWSetDataReceiveType: ", camera.LWGetReturnCodeDescriptor(ret))

    # 开启托盘识别
    ret = camera.LWSetPalletIdentifyEnable(handle, True)
    if ret != 0:
        print("LWSetPalletIdentifyEnable: ", camera.LWGetReturnCodeDescriptor(ret))

    # 设置帧率
    ret = camera.LWSetFrameRate(handle, 20)
    if ret != 0:
        print("LWSetFrameRate: ", camera.LWGetReturnCodeDescriptor(ret))

    ret = camera.LWSetOutputDO(handle, 1, 0)
    if ret != 0:
        print("LWSetOutputDO: ", camera.LWGetReturnCodeDescriptor(ret))

    ret, val = camera.LWGetOutputDO(handle, 1)
    if ret != 0:
        print("LWGetOutputDO: ", camera.LWGetReturnCodeDescriptor(ret)) 
    print("输出DO状态", val)

    # 获取当前时间
    now = datetime.now()
    # 格式化为字符串，精确到毫秒
    print(f"{now.strftime('%Y-%m-%d %H:%M:%S')}.{now.microsecond // 1000:03d}")

    # 开启数据流
    ret = camera.LWStartStream(handle)
    if ret != 0:
        print("LWStartStream: ", camera.LWGetReturnCodeDescriptor(ret))

    # camera.LWSetDataAlignEnable(handle, False)

    # 获取当前时间
    now = datetime.now()
    # 格式化为字符串，精确到毫秒
    print(f"{now.strftime('%Y-%m-%d %H:%M:%S')}.{now.microsecond // 1000:03d}")
    
    # 数据处理
    count = 0
    while count < 30:
        count += 1

        # 从数据流抓取一帧数据
        ret = camera.LWGetFrameReady(handle)
        if ret != 0:
            print("LWGetFrameReady: ", camera.LWGetReturnCodeDescriptor(ret))
            break

        # 获取指定类型数据
        ret, frame = camera.LWGetFrame(handle, LWFrameType.LW_RGB_FRAME)
        if ret != 0:
            print("LWGetFrame: ", camera.LWGetReturnCodeDescriptor(ret))
            break

        if count == 1:
            # 获取当前时间
            now = datetime.now()
            # 格式化为字符串，精确到毫秒
            print(f"{now.strftime('%Y-%m-%d %H:%M:%S')}.{now.microsecond // 1000:03d}")


        # 解析帧数据
        data = camera.LWGetDataFromFrame(frame)
        # print(data)

        # 图像化
        cv2.namedWindow("img", 0)
        # cv2.resizeWindow("img", 640, 480)
        # 非rgb数据
        # cv2.imshow("img", data.data) 
        # rgb数据
        cv2.imshow("img", cv2.cvtColor(data.data, cv2.COLOR_RGB2BGR))
        cv2.waitKey(100)

        # When the frame is point cloud data, point cloud rotation can be performed based on IMU data to present
        # specific effects.
        # ret, frame, matrix = camera.LWIMURotatePointCloud(frame)
        # if ret != 0:
        #     print("LWIMURotatePointCloud: ", camera.LWGetReturnCodeDescriptor(ret))
        # print(matrix)

        # Save the last frame of data.
        # if count == 2:
        #     ret = camera.LWSaveRgbAsImageFile("C:/Users/12267/Desktop/DATA/r2d001.bmp", frame)
        #     if ret != 0:
        #         print("LWSaveAsFile: ", camera.LWGetReturnCodeDescriptor(ret))

    # Close the device data stream.
    ret = camera.LWStopStream(handle)
    if ret != 0:
        print("LWStopStream: ", camera.LWGetReturnCodeDescriptor(ret))

    # Turn off the device.
    ret = camera.LWCloseDevice(handle)
    if ret != 0:
        print("LWCloseDevice: ", camera.LWGetReturnCodeDescriptor(ret))

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

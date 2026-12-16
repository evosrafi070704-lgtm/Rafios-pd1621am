LOCAL_PATH := $(call my-dir)

include $(CLEAR_VARS)
LOCAL_MODULE_TAGS := optional
LOCAL_C_INCLUDES := system/core/init
LOCAL_CPPFLAGS := -Wall -DANDROID_TARGET=\"msm8937\"
LOCAL_SRC_FILES := init_pd1621am.cpp
LOCAL_MODULE := libinit_pd1621am
include $(BUILD_STATIC_LIBRARY)

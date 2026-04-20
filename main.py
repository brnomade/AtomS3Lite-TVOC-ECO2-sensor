import os, sys, io
import M5
from M5 import *
from hardware import RGB
import network
import time
from unit import TVOCUnit
from hardware import Pin
from hardware import I2C
from umqtt import MQTTClient
import json



rgb = None
wlan_sta = None
i2c0 = None
mqtt_client = None
tvoc_0 = None


timeactual = None
co2baseline = None
co2actual = None
tvocbaseline = None
tvocactual = None
h2actual = None
ethanolactual = None


def setup():
  global rgb, wlan_sta, i2c0, mqtt_client, tvoc_0, timeactual, co2baseline, co2actual, tvocbaseline, tvocactual, h2actual, ethanolactual

  M5.begin()
  rgb = RGB()
  wlan_sta = network.WLAN(network.STA_IF)
  wlan_sta.active(False)
  wlan_sta.active(True)
  wlan_sta.connect('NotBT_DinGrocu_1200', 'Faj5RDVMS6fexKGzpC#')
  while not (wlan_sta.isconnected()):
    rgb.fill_color(0xff0000)
    time.sleep(1)
    rgb.fill_color(0xffffff)
  rgb.fill_color(0x009900)
  time.sleep(2)
  rgb.fill_color(0xffffff)
  i2c0 = I2C(0, scl=Pin(1), sda=Pin(2), freq=100000)
  tvoc_0 = TVOCUnit(i2c0)
  mqtt_client = MQTTClient('AtomS3Lite-tvoc-eco2', '192.168.1.183', port=1883, user='mqtt-tabby95', password='123', keepalive=120)
  mqtt_client.connect(clean_session=False)
  mqtt_client.publish('homeassistant/sensor/atoms3litetvoceco2/eco2/config', (json.dumps(({'name':'eCO2','state_topic':'atoms3litetvoceco2/eco2','unit_of_measurement':'ppm','device_class':'carbon_dioxide','unique_id':'atoms3litetvoceco2_eco2','device':({'identifiers':(['atom_s3_lite_tvoc_eco2'] * 1),'name':'Atom S3 Lite TVOC and eCO2 sensor','model':'M5 Atom S3 Lite','manufacturer':'M5Stack'})}))).encode(), qos=0)
  mqtt_client.publish('homeassistant/sensor/atoms3litetvoceco2/eco2_baseline/config', (json.dumps(({'name':'eCO2 Baseline','state_topic':'atoms3litetvoceco2/eco2_baseline','unit_of_measurement':'ppm','device_class':'carbon_dioxide','unique_id':'atoms3litetvoceco2_eco2_baseline','device':({'identifiers':(['atom_s3_lite_tvoc_eco2'] * 1),'name':'Atom S3 Lite TVOC and eCO2 sensor','model':'M5 Atom S3 Lite','manufacturer':'M5Stack'})}))).encode(), qos=0)
  mqtt_client.publish('homeassistant/sensor/atoms3litetvoceco2/tvoc/config', (json.dumps(({'name':'TVOC','state_topic':'atoms3litetvoceco2/tvoc','unit_of_measurement':'ppb','device_class':'volatile_organic_compounds_parts','unique_id':'atoms3litetvoceco2_tvoc','device':({'identifiers':(['atom_s3_lite_tvoc_eco2'] * 1),'name':'Atom S3 Lite TVOC and eCO2 sensor','model':'M5 Atom S3 Lite','manufacturer':'M5Stack'})}))).encode(), qos=0)
  mqtt_client.publish('homeassistant/sensor/atoms3litetvoceco2/tvoc_baseline/config', json.dumps(({'name':'TVOC Baseline','state_topic':'atoms3litetvoceco2/tvoc_baseline','unit_of_measurement':'ppb','device_class':'volatile_organic_compounds_parts','unique_id':'atoms3litetvoceco2_tvoc_baseline','device':({'identifiers':(['atom_s3_lite_tvoc_eco2'] * 1),'name':'Atom S3 Lite TVOC and eCO2 sensor','model':'M5 Atom S3 Lite','manufacturer':'M5Stack'})})), qos=0)
  mqtt_client.publish('homeassistant/sensor/atoms3litetvoceco2/h2/config', json.dumps(({'name':'H2','state_topic':'atoms3litetvoceco2/h2','unit_of_measurement':'ppm','unique_id':'atoms3litetvoceco2_h2','device':({'identifiers':(['atom_s3_lite_tvoc_eco2'] * 1),'name':'Atom S3 Lite TVOC and eCO2 sensor','model':'M5 Atom S3 Lite','manufacturer':'M5Stack'})})), qos=0)
  mqtt_client.publish('homeassistant/sensor/atoms3litetvoceco2/ethanol/config', json.dumps(({'name':'Ethanol','state_topic':'atoms3litetvoceco2/ethanol','unit_of_measurement':'ppm','unique_id':'atoms3litetvoceco2_ethanol','device':({'identifiers':(['atom_s3_lite_tvoc_eco2'] * 1),'name':'Atom S3 Lite TVOC and eCO2 sensor','model':'M5 Atom S3 Lite','manufacturer':'M5Stack'})})), qos=0)


def loop():
  global rgb, wlan_sta, i2c0, mqtt_client, tvoc_0, timeactual, co2baseline, co2actual, tvocbaseline, tvocactual, h2actual, ethanolactual
  M5.update()
  rgb.set_brightness(100)
  rgb.fill_color(0x6600cc)
  print(' ')
  timeactual = time.localtime()
  print((str((timeactual[2])) + str(((str('/') + str(((str((timeactual[1])) + str(((str('/') + str(((str((timeactual[0])) + str(((str(' ') + str(((str((timeactual[3])) + str(((str(':') + str(((str((timeactual[4])) + str(((str(':') + str((timeactual[5])))))))))))))))))))))))))))))))
  co2baseline = tvoc_0.baseline_co2eq()
  co2actual = tvoc_0.co2eq()
  print((str('CO2: baseline = ') + str(((str(co2baseline) + str(((str(' ppm | actual = ') + str(((str(co2actual) + str(' ppm'))))))))))))
  tvocbaseline = tvoc_0.tvoc()
  tvocactual = tvoc_0.baseline_tvoc()
  print((str('TVOC: baseline = ') + str(((str(tvocbaseline) + str(((str(' ppb | actual = ') + str(((str(tvocactual) + str(' ppb'))))))))))))
  h2actual = tvoc_0.raw_h2()
  ethanolactual = tvoc_0.raw_ethanol()
  print((str('H2 actual : ') + str(((str(h2actual) + str(' ppm'))))))
  print((str('Ethanol actual : ') + str(((str(ethanolactual) + str(' ppm'))))))
  print(' ')
  mqtt_client.publish('atoms3litetvoceco2/eco2', str(co2actual), qos=0)
  mqtt_client.publish('atoms3litetvoceco2/eco2_baseline', str(co2baseline), qos=0)
  mqtt_client.publish('atoms3litetvoceco2/tvoc', str(tvocactual), qos=0)
  mqtt_client.publish('atoms3litetvoceco2/tvoc_baseline', str(tvocbaseline), qos=0)
  mqtt_client.publish('atoms3litetvoceco2/h2', str(h2actual), qos=0)
  mqtt_client.publish('atoms3litetvoceco2/ethanol', str(ethanolactual), qos=0)
  rgb.set_brightness(0)
  rgb.fill_color(0xffffff)
  time.sleep(30)


if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
  except (Exception, KeyboardInterrupt) as e:
    try:
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")


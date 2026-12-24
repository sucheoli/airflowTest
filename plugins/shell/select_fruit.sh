FRUIT=$1        #입력변수 중 첫번째
if [ "$FRUIT" = APPLE ]; then
    echo "사과입니다."
elif [ "$FRUIT" = ORANGE ]; then
    echo "오렌지입니다."
elif [ "$FRUIT" = GRAPE ]; then
    echo "포도입니다."
else
    echo "과일이 아닙니다. 그럼 뭡니까?"
fi

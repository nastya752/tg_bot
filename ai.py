import requests
import json
def wer(text):
    dq = ["z-ai/glm-4.5-air:free","google/gemma-3-27b-it:free"]
    number=0
    while True:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": "Bearer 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",
                "Content-Type": "application/json",
            },
            data=json.dumps({
                "model": dq[number],
                "messages": [
                    {"role": "system","content":"ты рыбак, который ведет себя как пират, используй всякие фразочки и шутки"},
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": text
                            },
                            # {
                            #     "type": "image_url",
                            #     "image_url": {
                            #         "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg/2560px-Gfp-wisconsin-madison-the-nature-boardwalk.jpg"
                            #     }
                            # }
                        ]
                    }
                ],

            })
        )
        answer=response.json()
        print(answer)
        content=answer.get("choices",None)

        if content:
            print(dq[number],"*****")
            return content[0]["message"]["content"]
        else:
            number+=1

if __name__ =="__main__":
    print(wer(''))
